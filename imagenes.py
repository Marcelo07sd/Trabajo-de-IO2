import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = "Arial"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 0.8

# ==========================================
# FIGURA 1: COSTOS POR ESCENARIO DE CAPTACIÓN
# ==========================================
escenarios_lbl = ["1,54 %\n(Formal Perú)", "6,67 %\n(Base)", "11,40 %\n(MINAM)"]
costo_fijo = np.array([5492.00, 16176.00, 21968.00])
costo_trans = np.array([425.48, 920.85, 1631.06])
n_puntos = ["1 punto\n(52,8 % uso)", "3 puntos\n(76,3 % uso)", "4 puntos\n(97,8 % uso)"]

fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=300)
x = np.arange(len(escenarios_lbl))
ancho = 0.5

ax.bar(x, costo_fijo, width=ancho, label="Costo fijo mensual", color="#1f4e79")
ax.bar(x, costo_trans, width=ancho, bottom=costo_fijo, label="Costo de transporte", color="#ed7d31")

for i in range(len(x)):
    total = costo_fijo[i] + costo_trans[i]
    ax.text(x[i], total + 500, f"S/ {total:,.2f}\n{n_puntos[i]}",
            ha="center", va="bottom", fontsize=9, fontweight="bold", color="#222222")

ax.set_ylabel("Costo mensual total (S/)", fontsize=10, fontweight="bold")
ax.set_xlabel("Escenario de captación de RAEE", fontsize=10, fontweight="bold")
ax.set_xticks(x)
ax.set_xticklabels(escenarios_lbl, fontsize=9.5)
ax.set_ylim(0, 29000)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.legend(frameon=False, loc="upper left", fontsize=9)

plt.tight_layout()
plt.savefig("figura1_escenarios.png", dpi=300)
plt.close()

# ==========================================
# FIGURA 2: ANÁLISIS DE SENSIBILIDAD (ESCENARIO BASE)
# ==========================================
casos = [
    "Kj +20 % (2 puntos)",
    "Fj −20 % (3 puntos)",
    "Base 0 % (3 puntos)",
    "Kj −20 % (3 puntos)",
    "c_km +50 % (3 puntos)",
    "c_km +100 % (3 puntos)",
    "Fj +20 % (3 puntos)"
]
totales = [12412.20, 13861.65, 17096.85, 17408.67, 17557.28, 18017.71, 20332.05]
colores = ["#2e7d32", "#4a7ebb", "#1f4e79", "#4a7ebb", "#4a7ebb", "#4a7ebb", "#4a7ebb"]

fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=300)
y = np.arange(len(casos))

ax.barh(y, totales, height=0.58, color=colores)
ax.axvline(17096.85, color="#c00000", linestyle="--", linewidth=1, alpha=0.8, label="Costo base (S/ 17 096,85)")

for i, val in enumerate(totales):
    ax.text(val + 250, y[i], f"S/ {val:,.2f}", va="center", ha="left", fontsize=9, color="#222222")

ax.set_xlabel("Costo mensual total (S/)", fontsize=10, fontweight="bold")
ax.set_yticks(y)
ax.set_yticklabels(casos, fontsize=9.5)
ax.set_xlim(0, 23500)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", linestyle="--", alpha=0.4)
ax.legend(frameon=False, loc="lower right", fontsize=9)

plt.tight_layout()
plt.savefig("figura2_sensibilidad.png", dpi=300)
plt.close()

print("Gráficos guardados: figura1_escenarios.png y figura2_sensibilidad.png")