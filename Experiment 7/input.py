import cv2

# Read the video
cap = cv2.VideoCapture(r"C:\Users\gundu\Downloads\video.mp4")

# Check video
if not cap.isOpened():
    print("Video not found")
else:
    print("Video loaded successfully")

    # Display original video
    while True:
        ret, frame = cap.read()

        if not ret:
            break

        # Resize frame
        frame = cv2.resize(frame, (600, 400))

        # Display normal video
        cv2.imshow("Original Video", frame)

        if cv2.waitKey(30) & 0xFF == ord('q'):
            break

    cap.release()

# Read video again for slow motion
cap = cv2.VideoCapture(r"C:\Users\gundu\Downloads\video.mp4")

if cap.isOpened():
    print("Displaying Slow Motion Video")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.resize(frame, (600, 400))
        cv2.imshow("Slow Motion Video", frame)

        if cv2.waitKey(100) & 0xFF == ord('q'):
            break

    cap.release()

# Read video again for fast motion
cap = cv2.VideoCapture(r"C:\Users\gundu\Downloads\video.mp4")

if cap.isOpened():
    print("Displaying Fast Motion Video")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.resize(frame, (600, 400))
        cv2.imshow("Fast Motion Video", frame)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

    cap.release()

cv2.destroyAllWindows()
