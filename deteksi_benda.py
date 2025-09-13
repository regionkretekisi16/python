import cv2
from ultralytics import YOLO

# Load model YOLOv8 pre-trained
model = YOLO("yolov8n.pt")  # Model ringan, bisa ganti ke "yolov8m.pt" untuk akurasi lebih tinggi

# Buka kamera (0 untuk kamera bawaan)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()  # Ambil frame dari kamera
    if not ret:
        break  # Jika tidak bisa membaca frame, keluar dari loop

    # Prediksi deteksi objek
    results = model(frame)

    # Gambar hasil deteksi ke frame
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])  # Koordinat bounding box
            confidence = box.conf[0].item()  # Kepercayaan model
            label = model.names[int(box.cls[0].item())]  # Nama objek

            # Gambar kotak di sekitar objek
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} ({confidence:.2f})", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Tampilkan frame dengan deteksi objek
    cv2.imshow("Deteksi Benda", frame)

    # Tekan 'q' untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break  # Keluar dari loop saat tombol 'q' ditekan

# Tutup kamera dan jendela
cap.release()
cv2.destroyAllWindows()
