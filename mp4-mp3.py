from moviepy import VideoFileClip
import sys

src = sys.argv[1]
clip = VideoFileClip(src)
clip.audio.write_audiofile(src.rsplit(".", 1)[0] + ".mp3", bitrate="192k")
clip.close()