import numpy as np
import matplotlib.pyplot as plt

# Parameter
P0 = 50          # populasi awal (ekor)
r = 0.08         # laju pertumbuhan per bulan (8%)
t = np.linspace(0, 12, 121)  # waktu 0..12 bulan, langkah 0.1 bulan

# Hitung P(t)
P = P0 * np.exp(r * t)

# Titik-titik penting (bulan ke-1, 6, dan 12)
t_points = [1, 6, 12]
P_points = [P0 * np.exp(r * tp) for tp in t_points]

# Plot
plt.figure(figsize=(10, 6))
plt.plot(t, P, label='P(t) = P₀ e^{r·t}', color='green')
plt.scatter(t_points, P_points, color='red')

# Anotasi nilai populasi
for tp, pp in zip(t_points, P_points):
    plt.annotate(f"{pp:.2f}", (tp, pp), textcoords="offset points", xytext=(0,8), ha='center')

# Garis populasi awal
plt.axhline(P0, color='gray', linestyle='--', label='Populasi Awal (50)')

# Label dan judul grafik
plt.title('Simulasi Pertumbuhan Populasi Ikan (Model Eksponensial)')
plt.xlabel('Waktu (bulan)')
plt.ylabel('Jumlah ikan (ekor)')
plt.grid(True)
plt.legend()
plt.show()

# Cetak hasil perhitungan numerik
for tp, pp in zip(t_points, P_points):
    print(f"P({tp}) = {pp:.6f}")