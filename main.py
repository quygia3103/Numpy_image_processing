from pathlib import Path
import matplotlib.pyplot as plt
from image_ops import load, grayscale, negative, sepia, sobel

IN_DIR, OUT_DIR = Path("data"), Path("output")
OUT_DIR.mkdir(exist_ok=True)

for path in sorted(IN_DIR.iterdir()):
    if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".avif"}:
        print(f"Bỏ qua {path.name}: định dạng không hỗ trợ")
        continue
    try:
        img = load(path)
    except OSError as e:
        print(f"Bỏ qua {path.name}: {e}")
        continue

    g = grayscale(img)
    panels = [("Gốc", img / 255, None), ("Xám", g, "gray"),
              ("Âm bản", negative(img) / 255, None),
              ("Sepia", sepia(img) / 255, None),
              ("Biên Sobel", sobel(g), "gray")]

    fig, axes = plt.subplots(1, len(panels), figsize=(15, 3))
    for ax, (title, data, cmap) in zip(axes, panels):
        ax.imshow(data, cmap=cmap)
        ax.set_title(title)
        ax.axis("off")
    out = OUT_DIR / f"{path.stem}_ket_qua.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Đã lưu:", out)