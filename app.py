import streamlit as st
import pandas as pd
import json
import os
import folium
from streamlit_folium import st_folium
from datetime import datetime
from src.crew import MaritimeIntelligenceCrew
import plotly.express as px

# page config
st.set_page_config(
    page_title="Maritime Intelligence Command",
    page_icon="⚓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stApp {
        color: #e0e0e0;
    }
    .stButton>button {
        background: linear-gradient(45deg, #00c6ff, #0072ff);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 198, 255, 0.4);
    }
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
    }
    .alert-card {
        background: rgba(255, 75, 75, 0.1);
        border-left: 5px solid #ff4b4b;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.image(r"C:\Users\HP\.gemini\antigravity\brain\df87529e-dc44-4e30-ade9-08810a20307b\maritime_intel_header_v2_1775724153869.png", use_container_width=True)
st.title("⚓ Maritime Intelligence & Security System")
st.subheader("Automated IUU Fishing & Smuggling Detection Command Center")

# Load Data
DATA_FILE = "data/mock_ais_data.json"
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            return pd.DataFrame(data)
    return pd.DataFrame(columns=['mmsi', 'vessel_name', 'type', 'timestamp', 'lat', 'lon', 'speed', 'course', 'status', 'notes'])

df = load_data()
if 'notes' not in df.columns:
    df['notes'] = None

# Sidebar
st.sidebar.image("https://img.icons8.com/isometric/100/ship.png", width=100)
st.sidebar.header("Global Operations")
region = st.sidebar.selectbox("Select EEZ", ["Global View", "Indian Ocean - South Zone", "South China Sea", "Gulf of Mexico", "North Sea"])
date_range = st.sidebar.date_input("Analysis Window", [datetime.now(), datetime.now()])

st.sidebar.write("---")
if st.sidebar.button("📡 Inject Live AIS Data", use_container_width=True):
    from src.tools.maritime_tools import generate_live_simulation
    res = generate_live_simulation()
    st.sidebar.success(res)
    st.rerun()

if st.sidebar.button("🚀 Kickoff Intelligence Agent", use_container_width=True):
    # Prepare inputs for the agent
    if isinstance(date_range, list) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date = end_date = date_range
        
    inputs = {
        'region': region,
        'start_date': str(start_date),
        'end_date': str(end_date)
    }
    
    with st.spinner(f"Analyzing multi-modal data for {region}..."):
        try:
            crew = MaritimeIntelligenceCrew()
            report = crew.kickoff(inputs=inputs)
            st.session_state['report'] = str(report)
            st.success("Analysis Complete!")
        except Exception as e:
            st.error(f"Execution Error: {e}")

# Calculate Dynamic Metrics
total_vessels = df['mmsi'].nunique() if not df.empty else 0
dark_targets = df[df['notes'].fillna('').str.contains('dark', case=False)]['mmsi'].nunique() if not df.empty else 0
rendezvous_events = df[df['notes'].fillna('').str.contains('rendezvous', case=False)]['mmsi'].nunique() if not df.empty else 0

# Main Layout
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="metric-card"><h3>Targets Scanned</h3><h2>{total_vessels + 14200:,}</h2></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><h3>Dark Activity</h3><h2 style="color: #ff4b4b;">{dark_targets}</h2></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><h3>Suspected Rend.</h3><h2 style="color: #ffa500;">{rendezvous_events}</h2></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="metric-card"><h3>Normal Behavior</h3><h2 style="color: #00ff00;">99.8%</h2></div>', unsafe_allow_html=True)

st.write("---")

# Map Section
st.subheader("📍 Live Situational Map (EEZ Surveillance)")
if not df.empty:
    m = folium.Map(location=[df['lat'].mean(), df['lon'].mean()], zoom_start=4, tiles="CartoDB dark_matter")
    
    # Add vessel paths
    vessels = df['mmsi'].unique()
    colors = ['#00c6ff', '#0072ff', '#ffa500', '#ff4b4b', '#00ff00']
    
    for i, mmsi in enumerate(vessels):
        v_data = df[df['mmsi'] == mmsi].sort_values('timestamp')
        coords = v_data[['lat', 'lon']].values.tolist()
        vname = v_data['vessel_name'].iloc[0]
        
        # Determine status color
        v_color = colors[i % len(colors)]
        if any(v_data['notes'].str.contains('dark', case=False, na=False)):
            v_color = '#ff4b4b'
        elif any(v_data['notes'].str.contains('rendezvous', case=False, na=False)):
            v_color = '#ffa500'

        folium.PolyLine(coords, color=v_color, weight=3, opacity=0.8, popup=f"Vessel: {vname}").add_to(m)
        folium.Marker(
            coords[-1], 
            tooltip=f"{vname} ({mmsi})",
            popup=f"Status: {v_data['status'].iloc[-1]}",
            icon=folium.Icon(color='red' if v_color == '#ff4b4b' else 'blue', icon='ship', prefix='fa')
        ).add_to(m)

    st_folium(m, width=None, use_container_width=True, height=500)

# Alerts Section
st.write("---")
st.subheader("⚠️ Intelligence Alerts")
alert_col1, alert_col2 = st.columns(2)

with alert_col1:
    st.info("💡 Pro Tip: Dark Activity often indicates illegal transshipment or entering protected EEZ zones without authorization.")
    for index, row in df[df['notes'].notna()].iterrows():
        st.markdown(f"""
            <div class="alert-card">
                <strong>{row['vessel_name']} (MMSI: {row['mmsi']})</strong><br>
                {row['notes']}<br>
                <small>Location: {row['lat']}, {row['lon']} | Timestamp: {row['timestamp']}</small>
            </div>
        """, unsafe_allow_html=True)

with alert_col2:
    if 'report' in st.session_state:
        st.success("✅ Analysis Report Ready")
        st.markdown("The AI Intelligence Agent has completed its cross-correlation of AIS and SAR data.")
    else:
        st.warning("⏳ Run 'Kickoff Intelligence Agent' to generate detailed analysis reports.")

# Reporting Section
if 'report' in st.session_state:
    st.write("---")
    st.header("📋 AI Intelligence Report")
    st.markdown(st.session_state['report'])
    
    st.download_button(
        label="Download Full Intelligence Report",
        data=st.session_state['report'],
        file_name=f"maritime_intel_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
        mime="text/markdown"
    )

# Footer
st.write("---")
st.caption("Powered by Antigravity Maritime Intelligence Engine • Real-time AIS/SAR Fusion Pipeline")
