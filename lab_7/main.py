import cv2
import numpy as np

# Đọc ảnh xám
img = cv2.imread("anh(1).png", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Không đọc được ảnh!")
    exit()

# Kernel 3x3
kernel = [
    [1, 1, 1],
    [1, 1, 1],
    [1, 1, 1]
]

height, width = img.shape

# Ảnh kết quả
result = np.zeros((height, width), dtype=np.uint8)

# Tích chập thủ công
for i in range(1, height - 1):
    for j in range(1, width - 1):

        s = 0

        for m in range(3):
            for n in range(3):
                s += img[i + m - 1, j + n - 1] * kernel[m][n]

        s = s // 9  # Chuẩn hóa

        if s > 255:
            s = 255
        elif s < 0:
            s = 0

        result[i, j] = s

# Hiển thị
cv2.imshow("Anh goc", img)
cv2.imshow("Ket qua tich chap", result)

cv2.waitKey(0)
cv2.destroyAllWindows()