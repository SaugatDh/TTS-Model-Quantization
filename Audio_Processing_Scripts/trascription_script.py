import os
import pandas as pd
import azure.cognitiveservices.speech as speechsdk
from config import SECRET_KEY, REGION

# -------------------------------------------------------
# Load CSV (absolute path)
# -------------------------------------------------------
BASE_DIR = r"D:/Transformers/Transcribtion/scripts/"
CSV_PATH = os.path.join(BASE_DIR, "csv_file", "audio_segments_metadata.csv")
print(BASE_DIR)
print(CSV_PATH)


print("Loading CSV from:", CSV_PATH)

if os.path.exists(CSV_PATH):
    df_segments = pd.read_csv(CSV_PATH)
    print(f"Loaded {len(df_segments)} segments")
else:
    print(f"CSV not found at {CSV_PATH}")
    df_segments = pd.DataFrame()


# -------------------------------------------------------
# Main transcription function
# -------------------------------------------------------
def perform_speech_to_text_transcription(df_segments_input, secret_key, region,
                                         output_csv_filename='audio_transcriptions.csv',
                                         language="ne-NP"):

    if df_segments_input.empty or 'audio_file_path' not in df_segments_input.columns:
        print("Error: DataFrame empty or missing 'audio_file_path' column")
        return pd.DataFrame()

    speech_config = speechsdk.SpeechConfig(subscription=secret_key, region=region)
    speech_config.speech_recognition_language = language

    transcription_results = []

    print(f"Starting transcription for {len(df_segments_input)} segments...")

    for _, row in df_segments_input.iterrows():
        audio_file_path = row['audio_file_path']

        # Convert to absolute path
        if not os.path.isabs(audio_file_path):
            audio_file_path = os.path.join(BASE_DIR, audio_file_path)

        if not os.path.exists(audio_file_path):
            print(f"FILE MISSING: {audio_file_path}")
            transcription_results.append({
                'audio_file_path': audio_file_path,
                'transcription': 'FILE_NOT_FOUND',
                'status': 'Error'
            })
            continue

        audio_config = speechsdk.audio.AudioConfig(filename=audio_file_path)
        recognizer = speechsdk.SpeechRecognizer(
            speech_config=speech_config,
            audio_config=audio_config
        )

        try:
            result = recognizer.recognize_once_async().get()

            if result.reason == speechsdk.ResultReason.RecognizedSpeech:
                transcription = result.text
                status = 'Recognized'
                print(f"OK {os.path.basename(audio_file_path)} → {result.text}")

            elif result.reason == speechsdk.ResultReason.NoMatch:
                transcription = ""
                status = 'NoMatch'
                print(f"NOMATCH {os.path.basename(audio_file_path)}")

            else:
                cancellation = result.cancellation_details
                transcription = f"CANCELED: {cancellation.reason} - {cancellation.error_details}"
                status = 'Canceled'
                print(f"CANCELED {os.path.basename(audio_file_path)}: Reason={cancellation.reason}, Details={cancellation.error_details}")

            transcription_results.append({
                'audio_file_path': audio_file_path,
                'transcription': transcription,
                'status': status
            })

        except Exception as e:
            print(f"ERROR {audio_file_path}: {e}")
            transcription_results.append({
                'audio_file_path': audio_file_path,
                'transcription': f"ERROR: {e}",
                'status': 'Error'
            })

    df_out = pd.DataFrame(transcription_results)
    out_path = os.path.join(BASE_DIR, "csv_file", output_csv_filename)
    df_out.to_csv(out_path, index=False)

    print(f"Saved to {out_path}")
    print(df_out.head())

    return df_out


# -------------------------------------------------------
# Run transcription
# -------------------------------------------------------
if not df_segments.empty:
    df_transcriptions = perform_speech_to_text_transcription(
        df_segments,
        SECRET_KEY,
        REGION
    )
else:
    print("df_segments empty. Cannot transcribe.")
