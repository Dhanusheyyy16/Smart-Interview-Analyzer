import os
import whisper

def convert_speech_to_text(audio_file):
    # 1. Check if file exists
    if not os.path.exists(audio_file):
        return "Error: Audio file was not generated."

    # 2. Check if file is empty (0 bytes)
    if os.path.getsize(audio_file) == 0:
        return "Error: Audio file is empty. Please ensure the video has sound."

    try:
        # Load the smallest model to save memory
        model = whisper.load_model("base") 
        
        # Transcribe
        result = model.transcribe(audio_file, fp16=False) # fp16=False prevents CPU errors
        return result.get("text", "").strip()
        
    except Exception as e:
        print(f"Whisper Error: {e}")
        return f"Could not transcribe audio: {str(e)}"