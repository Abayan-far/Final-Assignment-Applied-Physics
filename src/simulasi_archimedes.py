"""Simulasi numerik dua model Archimedes dan pembuatan empat grafik."""

from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from model_archimedes import hitung_model_1, hitung_model_2, verifikasi

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
RES = ROOT / "results"


def simpan_csv(nama, kolom):
    jalur = RES / nama
    keys = list(kolom)
    with jalur.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(keys)
        for i in range(len(kolom[keys[0]])):
            writer.writerow([kolom[k][i] for k in keys])
    return jalur


def atur_gaya():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 10,
        "axes.titlesize": 11,
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "axes.grid": True,
        "grid.alpha": 0.28,
    })


def buat_grafik(d1, d2):
    atur_gaya()

    x = d1["kedalaman_m"] * 100
    fig, ax = plt.subplots(figsize=(7.2, 4.5))
    ax.plot(x, d1["gaya_apung_N"], linewidth=2.2, label="Gaya apung")
    ax.axvline(4, linestyle="--", linewidth=1.2, label="Balok tercelup penuh")
    ax.set(xlabel="Kedalaman sisi bawah balok, h (cm)", ylabel="Gaya apung, $F_B$ (N)",
           title="Gaya Apung terhadap Kedalaman Pencelupan")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "grafik_1_gaya_apung_vs_kedalaman.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 4.5))
    ax.plot(x, d1["berat_semu_N"], linewidth=2.2, label="Berat semu / tegangan neraca")
    ax.axvline(4, linestyle="--", linewidth=1.2, label="Balok tercelup penuh")
    ax.set(xlabel="Kedalaman sisi bawah balok, h (cm)", ylabel="Berat semu, $W_{app}$ (N)",
           title="Berat Semu terhadap Kedalaman Pencelupan")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "grafik_2_berat_semu_vs_kedalaman.png")
    plt.close(fig)

    rho = d2["massa_jenis_benda_kg_m3"]
    idx = int(np.where(np.isclose(rho, 900))[0][0])
    fig, ax = plt.subplots(figsize=(7.2, 4.5))
    ax.plot(rho, d2["persentase_tercelup"], marker="o", linewidth=2.2)
    ax.scatter([rho[idx]], [d2["persentase_tercelup"][idx]], s=65, zorder=3,
               label="SABIC PPcompound 5521")
    ax.annotate("900 kg/m³; 90,16%", (rho[idx], d2["persentase_tercelup"][idx]),
                xytext=(-105, -28), textcoords="offset points",
                arrowprops={"arrowstyle": "->", "lw": 0.9})
    ax.set(xlabel="Massa jenis benda, $\\rho_o$ (kg/m³)",
           ylabel="Volume tercelup (%)",
           title="Persentase Volume Tercelup terhadap Massa Jenis")
    ax.set_ylim(0, 100)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "grafik_3_persentase_tercelup_vs_massa_jenis.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 4.5))
    ax.plot(rho, d2["tinggi_tercelup_m"] * 100, marker="o", linewidth=2.2)
    ax.scatter([rho[idx]], [d2["tinggi_tercelup_m"][idx] * 100], s=65, zorder=3,
               label="SABIC PPcompound 5521")
    ax.annotate("900 kg/m³; 3,606 cm", (rho[idx], d2["tinggi_tercelup_m"][idx] * 100),
                xytext=(-110, -28), textcoords="offset points",
                arrowprops={"arrowstyle": "->", "lw": 0.9})
    ax.set(xlabel="Massa jenis benda, $\\rho_o$ (kg/m³)",
           ylabel="Tinggi tercelup (cm)",
           title="Tinggi Tercelup terhadap Massa Jenis")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "grafik_4_tinggi_tercelup_vs_massa_jenis.png")
    plt.close(fig)


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    RES.mkdir(parents=True, exist_ok=True)
    d1, d2 = hitung_model_1(), hitung_model_2()
    simpan_csv("tabel_model_1.csv", {
        "kedalaman_m": d1["kedalaman_m"],
        "volume_tercelup_m3": d1["volume_tercelup_m3"],
        "gaya_apung_N": d1["gaya_apung_N"],
        "gaya_berat_N": np.full_like(d1["kedalaman_m"], d1["gaya_berat_N"]),
        "tegangan_neraca_pegas_N": d1["tegangan_N"],
        "residu_kesetimbangan_N": d1["residu_kesetimbangan_N"],
    })
    simpan_csv("tabel_model_2.csv", {
        "massa_jenis_benda_kg_m3": d2["massa_jenis_benda_kg_m3"],
        "persentase_volume_tercelup": d2["persentase_tercelup"],
        "tinggi_tercelup_m": d2["tinggi_tercelup_m"],
        "volume_tercelup_m3": d2["volume_tercelup_m3"],
        "gaya_berat_N": d2["gaya_berat_N"],
        "gaya_apung_N": d2["gaya_apung_N"],
        "residu_kesetimbangan_N": d2["residu_kesetimbangan_N"],
    })
    buat_grafik(d1, d2)
    hasil = verifikasi()
    print("VERIFIKASI ANALITIS-KOMPUTASIONAL")
    for nama, nilai in hasil.items():
        print(f"{nama}: {nilai:.12g}")
    print("Semua pemeriksaan otomatis berhasil.")
    print(f"CSV: {RES}")
    print(f"Grafik: {FIG}")


if __name__ == "__main__":
    main()
