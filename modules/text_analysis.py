import os
from openai import AzureOpenAI

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)
def analyze_interview(text):
    prompt = f"""
    You are an interview communication evaluator. Evaluate the following interview answer.
    Return the response in this exact format:

    COMMUNICATION CLARITY
    - Strengths:
    - Weaknesses:

    CONFIDENCE LEVEL
    - Strengths:
    - Improvements:

    PROFESSIONALISM
    - Strengths:
    - Improvements:

    OVERALL INTERVIEW IMPRESSION
    (3–4 lines summary)

    Interview Answer:
    {text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def evaluate_audio(speech_speed, voice_variability, pause_segments, filler_words):

    prompt = f"""
You are an interview communication coach.

Evaluate the candidate's speech delivery.

Speech speed: {speech_speed} WPM
Voice variation: {voice_variability}
Pause segments: {pause_segments}
Filler words: {filler_words}

Provide the response in this format:

Speech Delivery Evaluation

Strengths
- bullet points

Areas for Improvement
- bullet points

Suggestions
- bullet points
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content
def evaluate_video(face_visibility, smile_frequency, head_stability):

    prompt = f"""
You are an interview body language evaluator.

Face visibility: {face_visibility} %
Smile frequency: {smile_frequency} %
Head stability: {head_stability}

Evaluate the candidate’s body language.

Provide the response in this format:

Body Language Evaluation

Strengths
- bullet points

Areas for Improvement
- bullet points

Suggestions
- bullet points
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content