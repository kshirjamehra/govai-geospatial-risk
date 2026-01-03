import pandas as pd
import folium

# 1. Load Data
try:
    df = pd.read_csv("clusters.csv")
    # Quick check to ensure columns exist
    if 'Lat' not in df.columns or 'Lon' not in df.columns:
        raise ValueError("Error: CSV file must have 'Lat' and 'Lon' columns.")
except Exception as e:
    print(f"Failed to load data: {e}")
    exit()

# 2. Create Map centered on the world
m = folium.Map(location=[20, 0], zoom_start=2, tiles="CartoDB dark_matter")

# 3. Define Colors based on Risk Score
def get_color(score):
    if score < 1.5: return "#00ff00"    # Bright Green (Safe)
    elif score < 2.5: return "#ffcc00"  # Yellow/Orange (Moderate)
    return "#ff0000"                    # Red (Danger)

# 4. Define HQ Coordinates (AWS US-East-1, Virginia)
hq_lat = 39.0438
hq_lon = -77.4874

# 5. Add Lines and Points
for index, row in df.iterrows():
    # ERROR WAS HERE: We must use 'Lat' and 'Lon' to match the CSV header
    site_lat = row['Lat']
    site_lon = row['Lon']
    
    # Draw the Dot
    folium.CircleMarker(
        location=[site_lat, site_lon],
        radius=6,
        color=get_color(row['Risk_Score']),
        fill=True,
        fill_color=get_color(row['Risk_Score']),
        fill_opacity=0.7,
        popup=f"{row['Provider']} - {row['City']} (GPI: {row['Risk_Score']})"
    ).add_to(m)

    # Draw a Line connecting to HQ (unless it IS the HQ)
    if row['City'] != "N. Virginia":
        folium.PolyLine(
            locations=[[hq_lat, hq_lon], [site_lat, site_lon]],
            color=get_color(row['Risk_Score']),
            weight=1,
            opacity=0.3
        ).add_to(m)

# 7. Add a Legend (Floating Box)
from branca.element import Template, MacroElement

template = """
{% macro html(this, kwargs) %}
<div style="position: fixed; 
     bottom: 50px; left: 50px; width: 150px; height: 130px; 
     border:2px solid grey; z-index:9999; font-size:14px;
     background-color:rgba(255, 255, 255, 0.8);
     padding: 10px; border-radius: 5px;">
     <b>Risk Levels</b><br>
     <i style="background:#00ff00;width:10px;height:10px;display:inline-block;border-radius:50%;"></i> Low Risk (Safe)<br>
     <i style="background:#ffcc00;width:10px;height:10px;display:inline-block;border-radius:50%;"></i> Medium Risk<br>
     <i style="background:#ff0000;width:10px;height:10px;display:inline-block;border-radius:50%;"></i> High Risk (Conflict)<br>
     <hr>
     <b>Lines:</b> Data Flow to US
</div>
{% endmacro %}
"""

macro = MacroElement()
macro._template = Template(template)
m.get_root().add_child(macro)

# 8. Save
m.save("ai_supply_chain_network.html")
print("✅ Map with Legend generated!")