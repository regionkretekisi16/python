import cv2
import numpy as np

# Load kedua gambar
img1 = cv2.imread("gambar1.png")
img2 = cv2.imread("gambar2.png")

# Cek apakah gambar berhasil dimuat
if img1 is None or img2 is None:
    print("Error: Gambar tidak ditemukan atau gagal dimuat.")
    exit()

# Konversi ke grayscale
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

# Pastikan ukuran gambar sama
gray2 = cv2.resize(gray2, (gray1.shape[1], gray1.shape[0]))

# Hitung Optical Flow menggunakan metode Farneback
flow = cv2.calcOpticalFlowFarneback(gray1, gray2, None, 0.5, 3, 15, 3, 5, 1.2, 0)

# Buat gambar untuk visualisasi hasil
h, w = gray1.shape
flow_img = np.zeros_like(img1)

# Buat grid untuk visualisasi Optical Flow
step = 10
for y in range(0, h, step):
    for x in range(0, w, step):
        fx, fy = flow[y, x]
        cv2.line(flow_img, (x, y), (int(x + fx), int(y + fy)), (0, 255, 0), 1)
        cv2.circle(flow_img, (x, y), 1, (0, 255, 0), -1)

# Gabungkan dengan gambar asli
result = cv2.addWeighted(img1, 0.7, flow_img, 0.3, 0)

# Simpan dan tampilkan hasil
cv2.imwrite("optical_flow_result.png", result)
cv2.imshow("Optical Flow", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
