import librosa
import numpy as np
import nltk

def analyze_audio(audio_path, transcript):

    y, sr = librosa.load(audio_path)

    duration = librosa.get_duration(y=y, sr=sr)

    words = nltk.word_tokenize(transcript)

    word_count = len(words)

    speech_speed = word_count / (duration / 60)

    if speech_speed < 120:
        speed_explanation = "Speech speed appears slower than typical conversation."
    elif speech_speed <= 170:
        speed_explanation = "Speech speed is within the normal conversational range."
    else:
        speed_explanation = "Speech may be too fast for comfortable listening."

    # -----------------------
    # Pitch Analysis
    # -----------------------

    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)

    pitch_values = pitches[pitches > 0]

    if len(pitch_values) > 0:
        average_pitch = np.mean(pitch_values)
        pitch_std = np.std(pitch_values)
    else:
        average_pitch = 0
        pitch_std = 0

    if pitch_std < 20:
        voice_explanation = "Voice may sound monotone."
    else:
        voice_explanation = "Good vocal variation detected."

    # -----------------------
    # Pause Detection
    # -----------------------

    silence = librosa.effects.split(y, top_db=20)

    pause_segments = len(silence)

    if pause_segments < 20:
        pause_explanation = "Smooth speech delivery."
    elif pause_segments < 80:
        pause_explanation = "Natural pauses present while explaining."
    else:
        pause_explanation = "Too many pauses detected."

    # -----------------------
    # Filler Words
    # -----------------------

    filler_words = ["um", "uh", "like", "you know", "basically"]

    used_fillers = []

    for word in filler_words:
        if word in transcript.lower():
            used_fillers.append(word)

    if len(used_fillers) == 0:
        filler_explanation = "Speech is fluent without filler words."
    elif len(used_fillers) <= 2:
        filler_explanation = "Minor hesitation detected but communication remains clear."
    else:
        filler_explanation = "Frequent filler words may affect clarity."

    # -----------------------
    # RETURN RESULTS
    # -----------------------

    return {
        "speech_speed": round(speech_speed, 2),
        "speech_explanation": speed_explanation,

        "pitch": round(average_pitch, 2),
        "voice_variability": round(pitch_std, 2),
        "voice_explanation": voice_explanation,

        "pause_segments": pause_segments,
        "pause_explanation": pause_explanation,

        "filler_words": used_fillers,
        "filler_explanation": filler_explanation
    }