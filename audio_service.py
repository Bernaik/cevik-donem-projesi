import os
from gtts import gTTS

def text_to_speech(text):

    os.makedirs("static/audio", exist_ok=True)

    tts = gTTS(
        text=text,
        lang='tr'
    )

    audio_path = "static/audio/story.mp3"

    tts.save(audio_path)

    return audio_path