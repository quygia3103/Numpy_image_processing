import time
from pathlib import Path
import numpy as np
from image_ops import load, grayscale, filter2d

def filter2d_loop(gray, kernel):  # bản vòng lặp thuần Python để so sánh
    k = kernel.shape[0] // 2
    p = np.pad(gray, k, mode="edge").tolist()
    kern, n = kernel.tolist(), kernel.shape[0]
    h, w = gray.shape
    out = [[0.0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            s = 0.0
            for i in range(n):
                for j in range(n):
                    s += kern[i][j] * p[y + i][x + j]
            out[y][x] = s
    return np.array(out)

def best_of(f, *args, repeat=3):
    best, res = float("inf"), None
    for _ in range(repeat):
        t = time.perf_counter()
        res = f(*args)
        best = min(best, time.perf_counter() - t)
    return best, res

path = next(Path("data").glob("*.jpg"))
gray = grayscale(load(path))[:200, :200]  # cắt 200x200 để bản vòng lặp không quá chậm
print(f"Ảnh: {path.name}, kích thước {gray.shape}")
for size in (3, 7):
    kernel = np.ones((size, size)) / size**2
    t_loop, r_loop = best_of(filter2d_loop, gray, kernel)
    t_np, r_np = best_of(filter2d, gray, kernel, repeat=30)
    assert np.allclose(r_loop, r_np)
    print(f"kernel {size}x{size}: vòng lặp {t_loop:.3f}s | NumPy {t_np*1000:.2f}ms | ~{t_loop/t_np:.0f} lần")