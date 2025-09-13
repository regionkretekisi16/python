from deepface import DeepFace
import cv2

cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    try:
        analysis = DeepFace.analyze(frame, actions=["emotion"])
        print(analysis)  # Lihat emosi wajah yang terdeteksi
    except:
        print("Mendeteksi wajah aneh...")

    cv2.imshow("Deteksi Wajah", frame)
    if cv2.waitKey(10) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
