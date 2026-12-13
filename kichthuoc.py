import os
from PIL import Image

folder = "data/"
sizes = []

for filename in os.listdir(folder):
    if filename.lower().endswith(".jpg"):
        img = Image.open(os.path.join(folder, filename))
        sizes.append(img.size)  # (width, height)

print("Danh sách kích thước:", sizes)
print("Nhỏ nhất:", min(sizes))
print("Lớn nhất:", max(sizes))