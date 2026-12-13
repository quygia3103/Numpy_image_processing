import numpy as np
from PIL import Image  # chỉ để đọc/ghi file


def load(path):
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float64)  # shape (H, W, 3)

def grayscale(img):
    return img @ np.array([0.299, 0.587, 0.114])  # shape (H, W)

def negative(img):
    return 255 - img

def sepia(img):
    m = np.array([[0.393, 0.769, 0.189],
                  [0.349, 0.686, 0.168],
                  [0.272, 0.534, 0.131]])
    return np.clip(img @ m.T, 0, 255)

def filter2d(gray, kernel):
    # shortcut: kernel vuông, cạnh lẻ; nâng cấp khi cần kernel bất kỳ
    k = kernel.shape[0] // 2
    p = np.pad(gray, k, mode="edge")
    h, w = gray.shape
    out = np.zeros_like(gray)
    for i in range(kernel.shape[0]):
        for j in range(kernel.shape[1]):
            out += kernel[i, j] * p[i:i + h, j:j + w]
    return out

def sobel(gray):
    gx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float64)
    return np.hypot(filter2d(gray, gx), filter2d(gray, gx.T))

# kiểm tra nhanh
assert np.allclose(grayscale(np.full((2, 2, 3), 255.0)), 255)
assert np.array_equal(negative(np.zeros((1, 1, 3))), np.full((1, 1, 3), 255.0))
assert np.allclose(filter2d(np.full((5, 5), 7.0), np.ones((3, 3)) / 9), 7)
assert np.allclose(sobel(np.full((5, 5), 7.0)), 0)