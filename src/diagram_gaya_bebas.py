"""Membuat dua diagram gaya bebas (FBD) menggunakan Matplotlib."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from model_archimedes import (
    MASSA_JENIS_AIR, MASSA_JENIS_ALUMINIUM, MASSA_JENIS_SABIC_PP5521,
    GRAVITASI, VOLUME_BENDA, LUAS_PENAMPANG, TINGGI
)

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"


def panah_gaya(ax, x, y0, y1, label, warna):
    ax.annotate("", xy=(x, y1), xytext=(x, y0),
                arrowprops=dict(arrowstyle="-|>", lw=2.2, color=warna))
    ax.text(x + 0.08, (y0 + y1) / 2, label, color=warna,
            fontsize=11, va="center", weight="bold")


def buat_model_1():
    h = 0.020
    fb = MASSA_JENIS_AIR * GRAVITASI * LUAS_PENAMPANG * h
    fg = MASSA_JENIS_ALUMINIUM * VOLUME_BENDA * GRAVITASI
    t = fg - fb

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.add_patch(Rectangle((0.25, 0.35), 0.5, 0.3, fill=False, lw=2.0, ec="#344955"))
    ax.text(0.5, 0.5, "Balok aluminium", ha="center", va="center", fontsize=12)
    panah_gaya(ax, 0.36, 0.65, 1.15, f"T = {t:.3f} N", "#D99A20")
    panah_gaya(ax, 0.50, 0.65, 0.98, f"$F_B$ = {fb:.3f} N", "#168A62")
    panah_gaya(ax, 0.64, 0.35, -0.15, f"$F_g$ = {fg:.3f} N", "#D64B40")
    ax.text(0.5, -0.30, r"Keseimbangan: $T + F_B - F_g = 0$",
            ha="center", fontsize=12)
    ax.set_title("Diagram Gaya Bebas Model 1 — Aluminium Ditahan Neraca Pegas", weight="bold")
    ax.set_xlim(0, 1.35); ax.set_ylim(-0.42, 1.35)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "fbd_model_1.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def buat_model_2():
    fg = MASSA_JENIS_SABIC_PP5521 * VOLUME_BENDA * GRAVITASI
    fb = fg
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.add_patch(Rectangle((0.25, 0.35), 0.5, 0.3, fill=False, lw=2.0, ec="#344955"))
    ax.text(0.5, 0.5, "Balok polipropilena", ha="center", va="center", fontsize=12)
    panah_gaya(ax, 0.40, 0.65, 1.15, f"$F_B$ = {fb:.3f} N", "#168A62")
    panah_gaya(ax, 0.60, 0.35, -0.15, f"$F_g$ = {fg:.3f} N", "#D64B40")
    ax.text(0.5, -0.30, r"Keseimbangan: $F_B - F_g = 0$",
            ha="center", fontsize=12)
    ax.set_title("Diagram Gaya Bebas Model 2 — Polipropilena Mengapung", weight="bold")
    ax.set_xlim(0, 1.35); ax.set_ylim(-0.42, 1.35)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "fbd_model_2.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    buat_model_1()
    buat_model_2()
    print("Dua diagram gaya bebas berhasil dibuat di folder figures/.")


if __name__ == "__main__":
    main()
