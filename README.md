# Geospatial Risk Assessment of Global AI Compute Infrastructure

![Status](https://img.shields.io/badge/Status-Research%20Prototype-blue)
![Focus](https://img.shields.io/badge/Focus-Supply%20Chain%20Security%20%26%20Geopolitics-red)
![Python](https://img.shields.io/badge/Python-3.10%2B-green)

## 📖 Abstract & Motivation

As Frontier AI models (GPT-5, Gemini Ultra) require exponentially growing compute clusters, the physical infrastructure hosting them becomes a critical vulnerability. This repository translates abstract **geopolitical risk** into a quantifiable **network topology**, mapping the fragility of the global AI supply chain.

The project addresses a high-priority research question for AI Governance: **"Sovereign Resilience."**
* **The Problem:** Current policy assumes "US-Domestic" infrastructure is the safest default.
* **The Hypothesis:** Rising internal volatility in the US (as measured by the Global Peace Index) renders it less resilient than neutral "Safe Haven" zones in Northern Europe for storing critical model weights.

---

## 🛠️ Methodology: Network Risk Modeling

### 🎯 Research Context
The global AI hardware supply chain relies on a "Hub-and-Spoke" dependency model. Intellectual Property (Weights/Code) flows from HQ nodes (San Francisco/London) to Compute Nodes (Data Centers) and is dependent on Hardware Nodes (Taiwan/Korea).

### 🧮 The Risk Scoring Algorithm
This simulation applies a **Stability Coefficient** to every node in the network based on the *2024 Global Peace Index (GPI)*.

The risk level $R$ of any given compute cluster $c$ is defined as:

$$R_c = \text{GPI}_{country} + \delta_{regional}$$

Where:
* $R_c$: The calculated Vulnerability Score (Lower is Safer).
* $\text{GPI}_{country}$: The national instability metric (1.0 = Peace, 3.5+ = Conflict).
* $\delta_{regional}$: A weighted penalty for proximity to active conflict zones (e.g., Middle East, Taiwan Strait).

The simulation categorizes nodes into three tiers:
1.  🟢 **Safe Havens ($R < 1.5$):** Northern Europe, Singapore. (Ideal for "Model Arks").
2.  🟡 **Moderate Risk ($1.5 < R < 2.5$):** USA, Mainland China. (Operational but vulnerable to internal polarization).
3.  🔴 **Critical Failure Points ($R > 2.5$):** Regional Conflict Zones.

---

## 📊 Visual Output

### Figure 1: Global Interdependence Network
*The map below visualizes data dependency flows centered on US-East-1. Yellow lines indicate connections to 'Moderate Risk' zones, while Green lines indicate 'Safe Havens'.*

![Global AI Supply Chain Network](network_map.png)

### Key Findings
1.  **The "Silicon Shield" Paradox:**
    * 90% of advanced logic chips originate from **Hsinchu (Taiwan)** and **Suwon (South Korea)**.
    * My analysis flags this corridor as a **Single Point of Failure** with a risk score of ~1.73, surrounded by high-volatility neighbors.
2.  **US vs. Euro-Stability:**
    * Contrary to standard doctrine, US-based infrastructure scores as **Yellow (Moderate Risk)** due to 2024 polarization metrics.
    * **Policy Recommendation:** Critical "Backup Weights" should be distributed to **Zurich, Stockholm, and Helsinki** (Green Zones) rather than consolidated solely in Northern Virginia.

---

## 🚀 Installation & Usage

### Prerequisites
* Python 3.10+
* `folium` (for geospatial rendering)
* `pandas` (for index processing)

### Setup
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/govai-geospatial-risk.git](https://github.com/YOUR_USERNAME/govai-geospatial-risk.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Simulation:**
    ```bash
    python map_risk.py
    ```
4.  **View the Dashboard:**
    Open `ai_supply_chain_network.html` in your browser to inspect the interactive risk map.

---

## 📚 Data Sources
* **Institute for Economics & Peace:** *Global Peace Index (2024)*.
* **Cloud Infrastructure Maps:** *AWS Global Infrastructure, Azure Geographies*.
* **Semiconductor Industry Association:** *Global Fab Locations*.

---
*Author: [Kshirja Mehra] | AI Governance & Analytics Portfolio*