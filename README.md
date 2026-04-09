# ⚓ Maritime Intelligence & Security System (MISS)

MISS is an autonomous, AI-driven maritime surveillance system designed to detect illegal activities such as IUU (Illegal, Unreported, and Unregulated) fishing and smuggling. It processes multi-modal data including AIS (Automatic Identification System) and SAR (Synthetic Aperture Radar) tracking.

## 🚀 Features
- **Autonomous Multi-Agent Analysis**: Uses CrewAI to coordinate specialized agents (Data Engineer, Anomaly Analyst, Intelligence Officer).
- **Dark Activity Detection**: Automatically flags vessels with AIS transmission gaps.
- **Rendezvous Logic**: Identifies suspicious close-proximity events between vessels.
- **Interactive Dashboard**: Real-time situational awareness map built with Streamlit and Folium.
- **AI-Generated Intelligence Reports**: Comprehensive markdown reports highlighting specific threats and recommended actions.

## 🛠️ Architecture
- **Control Plane**: `app.py` (Streamlit Dashboard) & `main.py` (CLI Agent).
- **Intelligence Engine**: `src/crew.py` (CrewAI orchestration).
- **Tools**: `src/tools/maritime_tools.py` (Gis/Temporal analysis).
- **Data**: `data/mock_ais_data.json` (Vessel tracking simulation).

## 🏃 Getting Started

1. **Setup Environment**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**:
   Create a `.env` file and add your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

3. **Run the Dashboard**:
   ```bash
   streamlit run app.py
   ```

4. **Run Agent (CLI)**:
   ```bash
   python main.py
   ```

## 📋 Project Status
- [x] Foundation: Multi-agent system implemented.
- [x] Visualization: Interactive map and metrics.
- [x] Analysis: AIS gap and rendezvous detection.
- [ ] Integration: Real-world AIS API integration (Scheduled).
- [ ] Enhancement: Advanced SAR imagery computer vision (Scheduled).

---
*Powered by Antigravity Maritime Intelligence Engine*
