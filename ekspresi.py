import cv2
from deepface import DeepFace

# Buka kamera
cap = cv2.VideoCapture(0)  # 0 untuk kamera default

while True:
    ret, frame = cap.read()  # Ambil frame dari kamera
    if not ret:
        break

    try:
        # Simpan sementara frame sebagai gambar
        cv2.imwrite("temp.jpg", frame)

        # Analisis ekspresi wajah
        result = DeepFace.analyze(img_path="temp.jpg", actions=['emotion'], enforce_detection=False)

        # Ambil emosi dominan
        dominant_emotion = result[0]['dominant_emotion']

        # Tampilkan teks di atas frame
        cv2.putText(frame, f"Ekspresi: {dominant_emotion.capitalize()}", 
                    (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    except Exception as e:
        print(f"Error: {e}")

    # Tampilkan hasil di jendela OpenCV
    cv2.imshow("Ekspresi Wajah", frame)

    # Tekan 'q' untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Tutup kamera dan jendela
cap.release()
cv2.destroyAllWindows()
