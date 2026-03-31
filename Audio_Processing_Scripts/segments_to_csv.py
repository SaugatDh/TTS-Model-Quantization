import pandas as pd
import os

def create_segment_dataframe_and_csv(segments_folder, output_csv_filename='audio_segments_metadata.csv'):
    """
    Scans a folder for WAV files, creates a DataFrame with file paths,
    and saves them to a CSV.
    """

    if not os.path.exists(segments_folder):
        print(f"Error: Folder '{segments_folder}' does not exist.")
        return pd.DataFrame()

    # Get only .wav files
    generated_segments_list = [
        os.path.join(segments_folder, f)
        for f in os.listdir(segments_folder)
        if f.lower().endswith(".wav")
    ]

    if not generated_segments_list:
        print("Error: No WAV segments found.")
        return pd.DataFrame()

    print(f"Found {len(generated_segments_list)} generated audio segments.")

    # Create DataFrame
    df = pd.DataFrame(generated_segments_list, columns=["audio_file_path"])

    # Save CSV
    df.to_csv(output_csv_filename, index=False, sep='|')
    print(f"CSV saved: {output_csv_filename}")

    return df


# ==== USE THIS PART ====
if __name__ == "__main__":
    segments_folder = r"D:\Transformers\Transcribtion\scripts\segments"
    output_csv_folder = r"D:\Transformers\Transcribtion\scripts\csv_file"
    # Ensure the output directory exists
    os.makedirs(output_csv_folder, exist_ok=True)
    output_csv_path = os.path.join(output_csv_folder, 'audio_segments_metadata.csv')
    create_segment_dataframe_and_csv(segments_folder, output_csv_path)
