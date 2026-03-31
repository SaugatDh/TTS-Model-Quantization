# Transcription Scripts Documentation

This document provides a detailed explanation of the scripts used for the audio transcription process.

## **IMPORTANT SECURITY WARNING**

The `config.py` file contains a **secret key**. This is a major security risk. **Anyone with this key can use your Azure account and incur costs.**

**IMMEDIATE ACTIONS REQUIRED:**
1.  **Invalidate the leaked key immediately** in your Azure portal.
2.  Remove the `config.py` file from your git history.
3.  Never commit secret keys or credentials to version control. Use environment variables or a secure key management service.
4.  Add `config.py` to your `.gitignore` file to prevent it from being committed in the future.

## Transcription Process Overview

The transcription process is divided into several steps, each handled by a specific script:

1.  **Video to Audio Conversion**: A video file is converted into a WAV audio file.
2.  **Audio Segmentation**: The WAV audio file is segmented into smaller audio chunks.
3.  **Segment Metadata Creation**: A CSV file is created containing the file paths of the audio segments.
4.  **Transcription**: The audio segments are transcribed using Azure's Speech-to-Text service.
5.  **Data Cleaning**: The transcribed data is cleaned to remove unsuccessful transcriptions and short sentences.

## Scripts

### 1. `config.py`

This file stores the configuration for the Azure Speech-to-Text service, including the secret key and region.

**Content:**
```python
SECRET_KEY="YOUR_AZURE_SECRET_KEY"
REGION="YOUR_AZURE_REGION"
```

### 2. `video_to_wav.py`

This script converts a video file to a WAV audio file with a 16kHz sampling rate.

**Usage:**
```bash
python video_to_wav.py <input_video_path> <output_wav_path>
```
-   `<input_video_path>`: Path to the input video file.
-   `<output_wav_path>`: Path to save the output WAV file.

### 3. `audio_to_segments.py`

This script segments a WAV audio file into smaller chunks of a specified duration. The segments are saved in a specified directory.

**Usage:**
The script needs to be modified to set the `input_video` variable to the path of your audio file.

```python
# Modify this line in the script
input_video = r"path/to/your/audio.wav"
```

Then run the script:
```bash
python audio_to_segments.py
```

### 4. `segments_to_csv.py`

This script scans the directory of audio segments and creates a CSV file containing the paths to all the audio segments.

**Usage:**
The script needs to be modified to set the `segments_folder` and `output_csv_folder` variables.

```python
# Modify these lines in the script
segments_folder = r"path/to/your/segments"
output_csv_folder = r"path/to/your/csv_folder"
```

Then run the script:
```bash
python segments_to_csv.py
```

### 5. `trascription_script.py`

This script transcribes the audio segments using the Azure Speech-to-Text service. It reads the audio segment paths from the CSV file created by `segments_to_csv.py`, sends each segment to the Azure API, and saves the transcriptions to a new CSV file.

**Usage:**
The script needs to be modified to set the `BASE_DIR` variable.

```python
# Modify this line in the script
BASE_DIR = r"path/to/your/scripts/folder"
```

Then run the script:
```bash
python trascription_script.py
```

### 6. `Cleaning.ipynb`

This Jupyter notebook cleans the transcribed data. It performs the following steps:
-   Reads the CSV file with the transcriptions.
-   Removes rows where the transcription was unsuccessful (`NoMatch` or `Canceled` status).
-   Removes rows with transcriptions that have less than 2 words.
-   Saves the cleaned data to a new CSV file named `cleaned_data.csv`.

**Usage:**
Open the notebook and run the cells sequentially. You might need to adjust the file paths in the notebook.
