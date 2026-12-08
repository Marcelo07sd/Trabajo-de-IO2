# Optimización de Localización de Puntos de Acopio de RAEE en Lima Sur (MILP)

Modelo de Programación Entera Mixta (MILP), basado en el Problema de Localización de Instalaciones Capacitadas (*Capacitated Facility Location Problem*, CFLP), para determinar la ubicación óptima y la asignación de flujos de puntos de acopio de Residuos de Aparatos Eléctricos y Electrónicos (RAEE) en seis distritos de Lima Sur: **Villa María del Triunfo (VMT), Villa El Salvador (VES), San Juan de Miraflores (SJM), Chorrillos, Pachacámac y Lurín**.

El modelo minimiza el costo mensual total (costos fijos de operación y costos de transporte) evaluando cuatro escenarios de tasa de captación y un análisis de sensibilidad sobre los parámetros clave.

---

## Estructura del repositorio

```text
├── app.py                        # Modelo MILP en PuLP/CBC (4 escenarios + sensibilidad)
├── distancias.py                 # Cálculo de matriz de distancias viales vía OSRM
├── imagenes.py                   # Generación de gráficos de resultados (300 DPI)
├── matriz_distancias_osrm.csv    # Salida generada por distancias.py (opcional)
├── figura1_escenarios.png        # Gráfico de costos y puntos por escenario
├── figura2_sensibilidad.png      # Gráfico del análisis de sensibilidad
└── README.md
```

---

## Requisitos

* Python 3.9 o superior
* Librerías de Python:
  * `pulp` (incluye el solver **CBC** por defecto)
  * `pandas`
  * `numpy`
  * `requests`
  * `matplotlib`

---

## Instalación y ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/tu-repositorio.git
   cd tu-repositorio
   ```

2. **Crear y activar un entorno virtual (opcional, recomendado):**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/macOS:
   source venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install pulp pandas numpy requests matplotlib
   ```

4. **Ejecutar los scripts:**
   * **Resolver el modelo MILP (escenarios y sensibilidad):**
     ```bash
     python app.py
     ```
   * **Recalcular la matriz de distancias viales (requiere conexión a internet):**
     ```bash
     python distancias.py
     ```
   * **Generar las figuras en alta resolución:**
     ```bash
     python imagenes.py
     ```

---

## Descripción técnica del modelo

* **Variables de decisión:**
  * $y_j \in \{0, 1\}$: 1 si se habilita un punto de acopio en el distrito $j$, 0 en caso contrario.
  * $x_{ij} \ge 0$: flujo mensual de RAEE (kg/mes) enviado desde el distrito $i$ hacia el punto $j$.
* **Parámetros base:**
  * Capacidad mensual por módulo: $K_j = 30\,000\text{ kg/mes}$ ($60\text{ m}^2$, $\rho = 250\text{ kg/m}^2$, $\tau = 2\text{ retiros/mes}$).
  * Costo unitario de transporte: $c_{km} = \text{S/ } 0{,}0035/\text{kg}\cdot\text{km}$ (referencia de camión de 4 t).
  * Distancias $D_{ij}$: rutas vehiculares obtenidas mediante OpenStreetMap / OSRM y simetrizadas entre sedes municipales.

---

## Resumen de resultados principales

| Escenario de captación | Estado | Puntos abiertos | Ubicaciones óptimas | Costo total (S/ mes) | Uso de capacidad (%) | Brecha (kg/mes) |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| 1,54 % (Formal Perú) | Óptimo | 1 | VMT | 5 917,48 | 52,84 | 0 |
| **6,67 % (Base)** | **Óptimo** | **3** | **VMT, SJM, Pachacámac** | **17 096,85** | **76,27** | **0** |
| 11,40 % (MINAM) | Óptimo | 4 | VMT, VES, SJM, Pachacámac | 23 599,06 | 97,77 | 0 |
| 22,30 % (Mundial) | Infactible | — | — | — | — | 49 511 |

* **Robustez:** La configuración del escenario base (VMT, SJM y Pachacámac) se mantiene invariante ante variaciones de $\pm 20\%$ en costos fijos ($F_j$), incrementos de hasta $+100\%$ en la tarifa de transporte ($c_{km}$) y reducciones de $-20\%$ en capacidad ($K_j$).
* **Sensibilidad a capacidad:** Un incremento de $+20\%$ en $K_j$ ($36\,000\text{ kg/mes}$) permite operar con solo 2 puntos (VMT y SJM), reduciendo el costo mensual en 27,4 % (S/ 12 412,20).
