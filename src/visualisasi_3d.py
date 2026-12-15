"""Membuat dua visualisasi geometri 3D menggunakan Matplotlib."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from model_archimedes import (
    PANJANG, LEBAR, TINGGI, MASSA_JENIS_AIR, MASSA_JENIS_ALUMINIUM,
    MASSA_JENIS_SABIC_PP5521, GRAVITASI, VOLUME_BENDA, LUAS_PENAMPANG
)

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"


def gambar_balok(ax, x0, x1, y0, y1, z0, z1, warna="#718895"):
    vertices = [
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)
    ]
    faces = [
        [vertices[i] for i in [0, 1, 2, 3]],
        [vertices[i] for i in [4, 5, 6, 7]],
        [vertices[i] for i in [0, 1, 5, 4]],
        [vertices[i] for i in [1, 2, 6, 5]],
        [vertices[i] for i in [2, 3, 7, 6]],
        [vertices[i] for i in [3, 0, 4, 7]],
    ]
    collection = Poly3DCollection(
        faces, facecolors=warna, edgecolors="#344955",
        linewidths=0.8, alpha=0.92
    )
    ax.add_collection3d(collection)


def bidang_air(ax):
    xx = [0.0, 0.15]
    yy = [-0.025, 0.085]
    X, Y = np.meshgrid(xx, yy)
    Z = np.zeros_like(X, dtype=float)
    ax.plot_surface(X, Y, Z, color="#8ed7ef", alpha=0.42,
                    edgecolor="#55afd0", linewidth=0.5, shade=False)
    ax.text(0.112, 0.071, 0.002, "Permukaan air (z = 0)", color="#1687B8", fontsize=8)


def panah(ax, start, delta, warna, label, offset=(0.0, 0.0, 0.0)):
    ax.quiver(*start, *delta, color=warna, arrow_length_ratio=0.16,
              linewidth=2.2, normalize=False)
    ax.text(start[0] + delta[0] + offset[0],
            start[1] + delta[1] + offset[1],
            start[2] + delta[2] + offset[2],
            label, color=warna, fontsize=9, weight="bold")


def dasar_axes(ax, zlim=(-0.065, 0.075)):
    ax.set_xlim(-0.035, 0.155)
    ax.set_ylim(-0.035, 0.095)
    ax.set_zlim(*zlim)
    ax.set_xlabel("X — panjang balok (m)", labelpad=8)
    ax.set_ylabel("Y — lebar balok (m)", labelpad=8)
    ax.set_zlabel("Z — posisi vertikal (m)", labelpad=5)
    ax.view_init(elev=25, azim=-58)
    ax.set_box_aspect((1.65, 1.1, 0.85))
    ax.grid(True, alpha=0.25)


def model_1():
    h = 0.020
    x0, y0 = 0.020, 0.010
    x1, y1 = x0 + PANJANG, y0 + LEBAR
    z0, z1 = -h, TINGGI - h
    fb = MASSA_JENIS_AIR * GRAVITASI * LUAS_PENAMPANG * h
    fg = MASSA_JENIS_ALUMINIUM * VOLUME_BENDA * GRAVITASI
    tension = fg - fb
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection="3d")
    bidang_air(ax)
    gambar_balok(ax, x0, x1, y0, y1, z0, z1)
    panah(ax, (x0 - 0.014, cy, -0.008), (0, 0, 0.035), "#168A62",
          f"$F_B$ = {fb:.3f} N", (-0.010, 0, 0.002))
    panah(ax, (x1 + 0.014, cy, 0.0), (0, 0, -0.043), "#D64B40",
          f"$F_g$ = {fg:.3f} N", (0.002, 0, -0.002))
    panah(ax, (x1 + 0.030, cy, z1), (0, 0, 0.040), "#D99A20",
          f"$T$ = {tension:.3f} N", (0.002, 0, 0.002))
    ax.set_title("MODEL 1 — BALOK ALUMINIUM DITAHAN NERACA PEGAS", pad=18, weight="bold")
    dasar_axes(ax)
    fig.text(0.12, 0.035, "Kedalaman sisi bawah h = 0,020 m; skema geometri dan vektor gaya.", fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG / "visualisasi_3d_model_1.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def model_2():
    fraksi = MASSA_JENIS_SABIC_PP5521 / MASSA_JENIS_AIR
    h_sub = fraksi * TINGGI
    x0, y0 = 0.020, 0.010
    x1, y1 = x0 + PANJANG, y0 + LEBAR
    z0, z1 = -h_sub, TINGGI - h_sub
    fg = MASSA_JENIS_SABIC_PP5521 * VOLUME_BENDA * GRAVITASI
    fb = fg
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection="3d")
    bidang_air(ax)
    gambar_balok(ax, x0, x1, y0, y1, z0, z1)
    panah(ax, (x0 - 0.014, cy, -0.004), (0, 0, 0.040), "#168A62",
          f"$F_B$ = {fb:.3f} N", (-0.010, 0, 0.002))
    panah(ax, (x1 + 0.020, cy, 0.0), (0, 0, -0.040), "#D64B40",
          f"$F_g$ = {fg:.3f} N", (0.002, 0, -0.002))
    ax.text(0.103, 0.072, 0.036, f"Tercelup = {100*fraksi:.2f}%", fontsize=9, color="#344955")
    ax.text(0.103, 0.072, 0.027, f"$h_{{sub}}$ = {100*h_sub:.3f} cm", fontsize=9, color="#344955")
    ax.set_title("MODEL 2 — POLIPROPILENA MENGAPUNG BEBAS", pad=18, weight="bold")
    dasar_axes(ax)
    fig.text(0.12, 0.035, "SABIC PPcompound 5521; visualisasi kesetimbangan statis.", fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG / "visualisasi_3d_model_2.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    model_1()
    model_2()
    print("Dua visualisasi 3D berhasil dibuat di folder figures/.")


if __name__ == "__main__":
    main()
