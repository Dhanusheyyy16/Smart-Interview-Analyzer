from modules.audio_extraction import extract_audio
from modules.speech_to_text import convert_speech_to_text
from modules.posture_detection import analyze_posture
from modules.text_features import analyze_text_features
from modules.audio_analysis import analyze_audio
from modules.video_analysis import analyze_video
# Updated import to include new evaluation functions
from modules.text_analysis import analyze_interview, evaluate_audio, evaluate_video

def run_interview_analysis(video_path):

    print("Starting Interview Analysis...")

    audio_path = "temp_audio.wav"
    extract_audio(video_path, audio_path)

    text = convert_speech_to_text(audio_path)

    # 1. Content Analysis
    language_result = analyze_interview(text)
    text_features = analyze_text_features(text)

    # 2. Audio Analysis (Using your specific keys)
    audio_features = analyze_audio(audio_path, text)
    
    # Trigger AI Evaluation for Audio
    # Note: len(audio_features["filler_words"]) converts the list to a number for the AI
    audio_ai_feedback = evaluate_audio(
        speech_speed=audio_features["speech_speed"],
        voice_variability=audio_features["voice_variability"],
        pause_segments=audio_features["pause_segments"],
        filler_words=len(audio_features["filler_words"]) 
    )

    # 3. Video & Posture Analysis
    video_features = analyze_video(video_path)
    posture_result = analyze_posture(video_path)
    
    # Trigger AI Evaluation for Video
    video_ai_feedback = evaluate_video(
        face_visibility=video_features["face_visibility"],
        smile_frequency=video_features["smile_frequency"],
        head_stability=video_features["head_stability"]
    )

    return {
        "speech_text": text,
        "language_analysis": language_result,
        "posture_analysis": posture_result,

        "text_features": text_features,
        "audio_features": audio_features,
        "video_features": video_features,

        "audio_ai_feedback": audio_ai_feedback,
        "video_ai_feedback": video_ai_feedback
    }