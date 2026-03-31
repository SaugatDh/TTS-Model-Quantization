# Audio Processing Scripts

## Overview
Utility scripts for audio preprocessing, segmentation, and conversion for speech processing pipelines.

## Contents

| File | Description |
|------|-------------|
| `audio_to_segments.py` | Split long audio files into smaller segments |
| `segments_to_csv.py` | Convert audio segments to CSV format with metadata |
| `video_to_wav.py` | Extract and convert video audio to WAV format |
| `trascription_script.py` | Batch transcription utility using Azure Speech SDK |
| `Cleaning.ipynb` | Notebook for data cleaning and validation |
| `config.py` | Configuration file for API keys and parameters |
| `Documentation.md` | Detailed usage guide |

## Usage

```bash
# Convert video to audio
python video_to_wav.py input.mp4 output.wav

# Split audio into segments
python audio_to_segments.py audio.wav --segment-duration 30

# Convert segments to CSV
python segments_to_csv.py /path/to/segments output.csv
```

## Requirements

- pydub
- ffmpeg
- pandas
- torchaudio
- azure-cognitiveservices-speech (for transcription)
