"""Membuat diagram alir metodologi penelitian dengan Matplotlib."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 10))
    ax.set_xlim(0, 10); ax.set_ylim(0, 14); ax.axis("off")

    steps = [
        (11.9, "Studi literatur dan penetapan parameter"),
        (9.9, "Penyusunan model matematis Prinsip Archimedes"),
        (7.9, "Implementasi perhitungan menggunakan Python dan NumPy"),
        (5.9, "Ekspor data CSV dan visualisasi menggunakan Matplotlib"),
        (3.9, "Verifikasi terhadap hasil perhitungan analitis"),
        (1.9, "Analisis hasil dan penarikan kesimpulan"),
    ]
    for y, label in steps:
        box = FancyBboxPatch((1.2, y), 7.6, 0.9,
                             boxstyle="round,pad=0.12,rounding_size=0.12",
                             linewidth=1.4, edgecolor="#344955", facecolor="#EAF4F8")
        ax.add_patch(box)
        ax.text(5, y + 0.45, label, ha="center", va="center", fontsize=10)
    for (y1, _), (y2, _) in zip(steps[:-1], steps[1:]):
        ax.add_patch(FancyArrowPatch((5, y1), (5, y2 + 0.9),
                                     arrowstyle="-|>", mutation_scale=14,
                                     linewidth=1.4, color="#344955"))
    ax.text(5, 13.25, "DIAGRAM ALIR METODOLOGI PENELITIAN",
            ha="center", va="center", fontsize=12, weight="bold")
    ax.text(5, 0.75, "Catatan: penelitian berupa pemodelan dan simulasi komputasional;\ntidak dilakukan eksperimen laboratorium.",
            ha="center", va="center", fontsize=9, style="italic")
    fig.tight_layout()
    fig.savefig(FIG / "diagram_alir_metodologi.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Diagram alir berhasil dibuat di folder figures/.")


if __name__ == "__main__":
    main()
