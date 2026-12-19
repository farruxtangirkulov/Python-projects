from pytubefix import YouTube
import tkinter as tk
from tkinter import filedialog
import subprocess
import os


def download_video(url, save_path):
    try:
        yt = YouTube(url)

        print(f"Video title: {yt.title}")

        video = yt.streams.filter(
            only_video=True,
            file_extension='mp4'
        ).order_by('resolution').desc().first()

        audio = yt.streams.filter(
            only_audio=True,
            mime_type='audio/mp4'
        ).order_by('abr').desc().first()

        if not video or not audio:
            print("No suitable streams found.")
            return

        print(f"Downloading {video.resolution} video...")

        video_path = video.download(
            output_path=save_path,
            filename="video.mp4"
        )

        audio_path = audio.download(
            output_path=save_path,
            filename="audio.mp4"
        )

        output_path = os.path.join(save_path, "downloaded_video.mp4")

        print("Combining video and audio...")

        subprocess.run([
            "ffmpeg", "-y",
            "-i", video_path,
            "-i", audio_path,
            "-c", "copy",
            output_path
        ], check=True)

        os.remove(video_path)
        os.remove(audio_path)

        print("Video downloaded successfully!")
        print(f"Saved to: {output_path}")

    except Exception as e:
        print(f"Error: {e}")


def open_file_dialog():
    folder = filedialog.askdirectory()

    if folder:
        print(f"Selected folder: {folder}")

    return folder


if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()

    video_url = input("Please enter YouTube URL: ")
    save_dir = open_file_dialog()

    if save_dir:
        print("Started download...")
        download_video(video_url, save_dir)
    else:
        print("Invalid save location.")


"""
IMPORTANT : IN ORDER TO RUN THIS PYTHON PROGRAM IN ANY OS(WINDOWS,LINUX AND MACOS) FOLLOW THE INSTRUCTIONS BELOW :


Windows (PowerShell)
----------------------------
A. Install FFmpeg
Method 1: Using Winget (recommended)

Open PowerShell and execute:
winget install --id Gyan.FFmpeg -e

Restart PowerShell and verify:
ffmpeg -version

B. Install pytubefix library:

py -m pip install pytubefix
---------------------------------


Linux (Ubuntu/Debian)
--------------------------------
A. Install FFmpeg

Open the terminal:
sudo apt update
sudo apt install ffmpeg
Verify:
ffmpeg -version

B. Install pytubefix library:

python -m pip install pytubefix
-----------------------------------


macOS
---------------------------------
A. Install FFmpeg

Open Terminal:
brew install ffmpeg
Verify:
ffmpeg -version


B. Install pytubefix library:

python -m pip install pytubefix
----------------------------------


"""