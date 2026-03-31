import subprocess
import os
import sys

# Debug: show working directory and arguments
print("DEBUG: CWD =", os.path.abspath("."))
print("DEBUG: argv =", sys.argv)

def video_to_wav(input_video_path: str, output_wav_path: str):
    """
    Convert a video file to a mono WAV with 16kHz sampling rate.
    Requires ffmpeg installed.
    """
    # Build ffmpeg command
    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_video_path,
        "-ac", "1",            # mono
        "-ar", "16000",        # sample rate 16k
        "-acodec", "pcm_s16le",
        output_wav_path
    ]
    subprocess.run(cmd, check=True)
    print(f"Converted {input_video_path} → {output_wav_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python video_to_wav.py input_video.mp4 output.wav")
        sys.exit(1)
    video_to_wav(sys.argv[1], sys.argv[2])
