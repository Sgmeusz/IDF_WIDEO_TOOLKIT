#!/home/hydra3/venv/bin/pythonimport os
from yt_dlp import YoutubeDL
import sys
import os 
import subprocess

os.system("clear")

HelloWord = print 

HelloWord("""
░▀█▀░█▀▄░█▀▀░░░█░█░▀█▀░█▀▄░█▀▀░█▀█░░░▀█▀░█▀█░█▀█░█░░░█░█░▀█▀
░░█░░█░█░█▀▀░░░█▄█░░█░░█░█░█▀▀░█░█░░░░█░░█░█░█░█░█░░░█▀▄░░█░
░▀▀▀░▀▀░░▀░░░░░▀░▀░▀▀▀░▀▀░░▀▀▀░▀▀▀░░░░▀░░▀▀▀░▀▀▀░▀▀▀░▀░▀░▀▀▀
International Defense Force Wideo Toolkit - by  Sgmeusz https://github.com/Sgmeusz/
""")

HelloWord("(1) Downland youtube wideo mp4")
HelloWord("(2) mp4 to mp3")
HelloWord("(3) Downland youtube wideo as mp3 only sound!!")
HelloWord("(4)Exit")
HelloWord("")
HelloWord("soon search and downland")
HelloWord("")
choice = input("chose")


if choice == "1":
    url = input("Url to wideo: ")

    with YoutubeDL() as ydl:
        ydl.download([url])
        HelloWord("")
        HelloWord("You can change to mp4 form .webm")
    
elif choice == "2":
    file = input("Name of file or path:")
    subprocess.run([sys.executable, "/home/hydra3/hack/mp4-mp3.py", file])

elif choice == "3":
    url = input("Url to wideo: ").strip()
    nazwa = input("File name (without .mp3): ").strip() or "%(title)s"

    opcje = {
        "format": "bestaudio/best",
        "outtmpl": nazwa + ".%(ext)s",
        "noplaylist": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }
    with YoutubeDL(opcje) as ydl:
        ydl.download([url])
    HelloWord("Done!")


else:
    HelloWord("Day of piracy is over. For today🏴‍☠️. SEE YOU LATER ON SHIP ")