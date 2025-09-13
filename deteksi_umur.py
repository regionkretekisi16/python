import cv2
from deepface import DeepFace

# Buka kamera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Deteksi wajah dan prediksi umur
    try:
        analysis = DeepFace.analyze(frame, actions=["age"], enforce_detection=False)
        age = analysis[0]['age']

        # Tampilkan umur di layar
        text = f"Umur: {age} tahun"
        cv2.putText(frame, text, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
    except:
        pass

    # Tampilkan hasil
    cv2.imshow("Deteksi Umur", frame)

    # Tekan 'q' untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
