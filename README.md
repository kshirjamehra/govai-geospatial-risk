# Geospatial Risk Assessment of AI Compute Infrastructure

### 🎯 Objective
To visualize the physical vulnerability of the global AI supply chain by correlating Hyperscale Data Center locations with 2024 Global Peace Index (GPI) volatility scores.

### 📊 Methodology
* **Data Sources:** Mapped 40+ critical AI nodes (Chip Fabs in Taiwan, Hyperscalers in US/EU, Research Labs in UK).
* **Risk Modeling:** Assigned "Stability Scores" based on 2024 Geopolitical Risk data.
* **Network Topology:** Simulated data dependency flows using a hub-and-spoke model centered on US-East-1.

### 🚀 Key Findings
* **The "Silicon Shield" Vulnerability:** 90% of advanced AI chips originate from a high-risk zone (Taiwan/Korea), creating a single point of failure.
* **US Stability Myth:** Domestic US infrastructure shows moderate risk (Yellow) due to internal polarization, suggesting Northern Europe (Green) is a more resilient backup location.

### 🛠️ Usage
1. Install dependencies:
   ```bash
   pip install pandas folium