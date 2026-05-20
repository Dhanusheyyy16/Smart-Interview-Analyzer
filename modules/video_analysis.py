import cv2
import numpy as np

def analyze_video(video_path):
    try:
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
        
        cap = cv2.VideoCapture(video_path)
        frame_count = 0
        face_detected_frames = 0
        smile_frames = 0
        head_positions = []
        
        if not cap.isOpened():
            return {"error": "Could not open video file"}

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            if frame_count % 5 != 0:
                continue
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) > 0:
                face_detected_frames += 1
                (x, y, w, h) = sorted(faces, key=lambda f: f[2]*f[3], reverse=True)[0]
                head_positions.append(x + w/2)
                
                roi_gray = gray[y:y+h, x:x+w]
                smiles = smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
                if len(smiles) > 0:
                    smile_frames += 1
                    
        cap.release()

        if face_detected_frames < 5:
            eye_contact_result = "Need better camera framing"
            smile_percent = 0
            head_stability = "N/A"
        else:
            eye_contact_result = "Face clearly visible during interview"
            smile_percent = (smile_frames / face_detected_frames) * 100
            head_variation = np.std(head_positions) if head_positions else 0
            head_stability = "Stable" if head_variation < 15 else "Frequent movement"

        return {
            "face_visibility": round((face_detected_frames/frame_count)*100,2),

            "face_explanation": "Candidate maintains steady camera presence throughout.",

            "smile_frequency": round(smile_percent,2),

            "smile_explanation": "Candidate appears friendly and engaging with frequent smiles." if smile_percent > 30 else "Limited smiling detected.",

            "head_stability": "Stable" if head_variation < 15 else "Frequent movement",

            "head_explanation": "Head and camera position are very stable." if head_variation < 15 else "Frequent movement detected."
        }
    except Exception as e:
        return {"error": str(e)}