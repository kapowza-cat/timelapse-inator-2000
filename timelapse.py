import subprocess
from moviepy import VideoFileClip
import os
import sys
import time

# Get filepath
ffmpeg_path = "C:\\Users\\ryana\\OneDrive\\other\\Documents\\ffmpeg-8.0.1-essentials_build\\bin\\ffmpeg.exe"
destination_path = input("Enter filepath of clips ")
speedup = 1

# Confirm filepath
if not os.path.isdir(destination_path):
    print("Path does not exist")
    time.sleep(0.5)
    sys.exit()
os.chdir(destination_path)
print(f"Path: {destination_path}")


# Create list.txt
ext = ".mp4"
files = [f for f in os.listdir('.') if f.lower().endswith(ext)]
files.sort()
print("Found files:", files)
with open("list.txt", "w") as out:
    for f in files:
        out.write(f"file '{f}'\n")

# Calculate speedup
target = int(input("How long should the resulting timelapse be? (in seconds) "))
print("Checking length of clips...")

total_seconds = 0
for filename in os.listdir(destination_path):
    if filename.lower().endswith((".mp4", ".mov", ".avi", ".mkv")):
        clip_path = os.path.join(destination_path, filename)
        with VideoFileClip(clip_path) as clip:
            total_seconds += clip.duration

print("Total length in seconds:", total_seconds)
speedup = round(total_seconds/target)
print(f"Speeding up video by {speedup}")

# Run ffmpeg
print("Starting ffmpeg...")
print("This will take some time. You can leave the program running in the background, but it will consume a lot of CPU.")
time.sleep(2)
subprocess.run(
    f'{ffmpeg_path} -f concat -safe 0 -i list.txt -vf "setpts=PTS/{speedup}" -c:v libx264 -preset fast -crf 20 timelapse.mp4',
    shell=True
)