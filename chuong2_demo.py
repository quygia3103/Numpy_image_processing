import numpy as np

# 2.1 ndarray, shape, dtype
img = np.array([[[255, 0, 0], [0, 255, 0]]], dtype=np.uint8)  # ảnh 1x2 pixel, 3 kênh màu
print(img.shape, img.dtype)
print(np.array([250], dtype=np.uint8) + 10)       # tràn số
print(img.astype(np.float64).dtype)

# 2.2 Slicing
a = np.arange(16).reshape(4, 4)
print(a[0:3, 0:3])
print(a[1:4, 1:4])
v = a[0:2, 0:2]
v[0, 0] = 99
print(a[0, 0])                           # slicing là "góc nhìn", không sao chép

# 2.3 Vectorization và broadcasting
x = np.array([[10, 200], [30, 40]])
print(255 - x)
print(np.clip(x + 100, 0, 255))

# 2.4 Nhân ma trận
w = np.array([0.299, 0.587, 0.114])
pixel = np.array([200, 100, 50])
print(pixel @ w)
im = np.zeros((2, 2, 3)); im[...] = pixel
print((im @ w).shape)
assert np.allclose(im @ w, 124.2)