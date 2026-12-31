import streamlit as st


def show_sidebar():

    st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #123F2D 0%, #0D3022 100%) !important;
    }
    [data-testid="stSidebar"] h2 {
        color: white !important;
        font-size: 27px !important;
        font-weight: 900 !important;
    }
    .sidebar-brand-text {
        color: #B9D9C3 !important;
        font-size: 11px;
        letter-spacing: 1.5px;
    }
    .nav-label {
        color: #A9CBB5 !important;
        font-size: 11px;
        font-weight: 800;
        margin-top: 25px;
        margin-bottom: 12px;
    }
    [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {
        background: #1A5038 !important;
        border: 1px solid #32694C;
        border-radius: 10px;
        padding: 12px 14px;
        margin-bottom: 10px;
    }
    [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] p {
        color: white !important;
        font-weight: 700 !important;
    }
    .sidebar-status {
        background: #1A5038;
        border: 1px solid #47745A;
        border-radius: 12px;
        padding: 14px;
        margin-top: 30px;
        color: white;
    }
    .sidebar-footer {
        color: #A9CBB5;
        font-size: 11px;
        text-align: center;
        margin-top: 22px;
    }
    </style>
    """, unsafe_allow_html=True)

    with st.sidebar:

        st.markdown("""
        <h2>🌿 FIREGUARD</h2>
        <div class="sidebar-brand-text">
        FOREST INTELLIGENCE SYSTEM
        </div>
        <hr style="border-color:#47745A">
        <div class="nav-label">MAIN MENU</div>
        """, unsafe_allow_html=True)

        st.page_link("app.py", label="Mission Control", icon="🏠")

        st.page_link(
            "pages/2_Monitoring_Results.py",
            label="Monitoring Results",
            icon="📊"
        )

        st.page_link(
            "pages/3_AI_Detection.py",
            label="AI Detection",
            icon="🛰️"
        )

        st.markdown("""
        <div class="sidebar-status">
            <b>SYSTEM STATUS</b><br><br>
            🟢 ONLINE<br>
            <small>Autonomous Monitoring Ready</small>
        </div>
        <div class="sidebar-footer">
            FIREGUARD v1.0<br>
            AI-Powered Forest Monitoring
        </div>
        """, unsafe_allow_html=True)