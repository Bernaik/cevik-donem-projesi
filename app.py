from flask import Flask, render_template, request
import sqlite3
from database import init_db
from llm_service import generate_prompt, generate_story
from audio_service import text_to_speech
from video_service import create_video

app = Flask(__name__)

init_db()


@app.route("/", methods=["GET", "POST"])
def index():

    generated_story = ""
    generated_prompt = ""
    audio_file = ""

    if request.method == "POST":

        topic = request.form["topic"]

        generated_prompt = generate_prompt(topic)

        generated_story = generate_story(generated_prompt)

        audio_file = text_to_speech(generated_story)
        video_file = create_video(generated_story)

        conn = sqlite3.connect("database.db")

        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO stories (topic, story) VALUES (?, ?)", (topic, generated_story)
        )

        conn.commit()

        conn.close()

    return render_template(
        "index.html",
        story=generated_story,
        prompt=generated_prompt,
        audio=audio_file,
        video=video_file if request.method == "POST" else "",
    )


if __name__ == "__main__":
    app.run(debug=True)
