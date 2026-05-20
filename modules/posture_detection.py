import cv2

def analyze_posture(video_path):

    cap = cv2.VideoCapture(video_path)

    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

    cap.release()

    # Simple placeholder posture score
    posture_score = min(frame_count / 50, 100)

    return f"Posture Score: {round(posture_score,2)}%"