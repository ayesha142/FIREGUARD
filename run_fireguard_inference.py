
import sys
import json
from pathlib import Path

import numpy as np
import tifffile
from PIL import Image

from huggingface_hub import snapshot_download

# Find the already downloaded model
model_dir = Path(snapshot_download(
    repo_id="neet1797/burn2scar-unet-r34",
    allow_patterns=["config.json", "model.safetensors", "predict.py"]
))

sys.path.insert(0, str(model_dir))
from predict import load_model, predict_array

def main():
    if len(sys.argv) < 2:
        raise ValueError("Please provide a Sentinel-2 TIFF path.")

    input_path = Path(sys.argv[1])
    output_dir = Path(__file__).resolve().parent

    print("1. Loading satellite image...", flush=True)
    image = tifffile.imread(str(input_path))
    image = np.squeeze(image)

    if image.ndim != 3:
        raise ValueError(f"Expected a 3D TIFF, received shape {image.shape}")

    if image.shape[-1] == 13:
        image = np.moveaxis(image, -1, 0)
    elif image.shape[0] != 13:
        raise ValueError(
            f"Model requires 13 Sentinel-2 bands. Received {image.shape}"
        )

    print("2. Loading trained AI model...", flush=True)
    net, config = load_model(str(model_dir), device="cpu")

    print("3. Running actual AI prediction...", flush=True)
    prediction = predict_array(
        net, config, image, device="cpu", batch=2
    )

    npy_path = output_dir / "fireguard_uploaded_prediction.npy"
    png_path = output_dir / "fireguard_uploaded_prediction.png"
    report_path = output_dir / "fireguard_uploaded_report.json"

    np.save(npy_path, prediction)

    # Create a visual RGB preview using Sentinel-2 B04, B03, B02
    rgb = image[[3, 2, 1]].astype(np.float32)
    rgb = rgb / float(config["scale"])

    preview = np.zeros((rgb.shape[1], rgb.shape[2], 3), dtype=np.uint8)

    for channel in range(3):
        band = rgb[channel]
        valid = band[np.isfinite(band)]

        if valid.size:
            low, high = np.percentile(valid, [2, 98])
            if high <= low:
                high = low + 0.001
            scaled = np.clip((band - low) / (high - low), 0, 1)
            preview[:, :, channel] = (scaled * 255).astype(np.uint8)

    # Overlay fresh burns in red and old burns in orange
    fresh = prediction == 2
    old = prediction == 3

    overlay = preview.copy()
    overlay[fresh] = (
        overlay[fresh].astype(np.float32) * 0.35
        + np.array([255, 35, 20]) * 0.65
    ).astype(np.uint8)

    overlay[old] = (
        overlay[old].astype(np.float32) * 0.35
        + np.array([255, 145, 0]) * 0.65
    ).astype(np.uint8)

    panels = np.concatenate([preview, overlay], axis=1)
    Image.fromarray(panels).save(png_path)

    valid = prediction != 255
    shares = {}

    for name, value in zip(config["classes"], config["mask_values"]):
        shares[name] = round(
            float((prediction[valid] == value).mean() * 100), 2
        ) if valid.any() else 0.0

    report = {
        "input_file": input_path.name,
        "image_shape": list(image.shape),
        "valid_pixels": int(valid.sum()),
        "class_percentages": shares,
        "prediction_file": str(npy_path),
        "preview_file": str(png_path)
    }

    report_path.write_text(json.dumps(report, indent=4))

    print("===== PREDICTION SUCCESS =====", flush=True)
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()

