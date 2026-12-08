import requests
import pandas as pd
import numpy as np

# Coordenadas (latitud, longitud) referenciales de los palacios municipales
# Puedes verificarlas haciendo clic derecho en cada sede en Google Maps
sedes = {
    "VMT":        (-12.1628, -76.9436),
    "VES":        (-12.2127, -76.9371),
    "SJM":        (-12.1593, -76.9718),
    "Chorrillos": (-12.1684, -77.0241),
    "Pachacámac": (-12.2294, -76.8595),
    "Lurín":      (-12.2738, -76.8692),
}

nombres = list(sedes.keys())
# OSRM exige el orden longitud,latitud
coords_osrm = ";".join(f"{lon},{lat}" for lat, lon in sedes.values())

url = f"https://router.project-osrm.org/table/v1/driving/{coords_osrm}"
params = {"annotations": "distance"}

res = requests.get(url, params=params, timeout=15).json()

# Convertir de metros a kilómetros
dist_km = np.array(res["distances"]) / 1000.0

# Simetrizar promediando ida y vuelta (por calles de un solo sentido) y fijar diagonal en 0
dist_sim = (dist_km + dist_km.T) / 2.0
np.fill_diagonal(dist_sim, 0.0)

df = pd.DataFrame(np.round(dist_sim, 2), index=nombres, columns=nombres)
print(df)

# Opcional: exportar directo a Excel/CSV para copiar a Word
df.to_csv("matriz_distancias_osrm.csv")