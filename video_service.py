from moviepy import *
from moviepy.video.fx import FadeIn, FadeOut


def create_video(story_text):

    image_paths = [
        "static/images/scene1.jpg",
        "static/images/scene2.jpg",
        "static/images/scene3.jpg"
    ]

    clips = []

    for path in image_paths:
        clip = (
            ImageClip(path)
            .resized(width=1280, height=720)
            .with_duration(5)
            .with_effects([FadeIn(1), FadeOut(1)])
        )

        clips.append(clip)

    final_video = concatenate_videoclips(clips, method="compose")

    audio = AudioFileClip("static/audio/story.mp3")
    final_video = final_video.with_audio(audio)

    subtitle = TextClip(
        text=story_text[:180],
        font_size=35,
        color="white",
        bg_color="black",
        size=(1200, None),
        method="caption"
    ).with_duration(final_video.duration).with_position(("center", "bottom"))

    final_video = CompositeVideoClip([final_video, subtitle])

    output_path = "static/videos/story_video.mp4"

    final_video.write_videofile(
        output_path,
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    return output_path