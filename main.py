from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
from modules.interview_pipeline import run_interview_analysis

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("upload.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    video = request.files["video"]

    video_path = os.path.join(UPLOAD_FOLDER, video.filename)
    video.save(video_path)

    result = run_interview_analysis(video_path)

    return render_template("result.html", result=result)


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)