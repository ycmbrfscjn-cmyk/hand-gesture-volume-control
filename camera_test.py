import cv2

def main():
    cap = cv2.VideoCapture(0)  # 0 = varsayılan kamera

    if not cap.isOpened():
        print("Kamera açılamadı. Kamera izni veya kamera ID sorunu olabilir.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Kameradan görüntü alınamadı.")
            break

        cv2.imshow("Camera Test - ESC to exit", frame)

        # ESC (27) ile çık
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()