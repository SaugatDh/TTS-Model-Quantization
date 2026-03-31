import os
from pydub import AudioSegment
import random

def segment_and_export_audio(input_file_path, min_duration_ms=3000, max_duration_ms=4000, target_sample_rate=16000, output_dir='extracted_segments'):

    print(f"Starting segmentation and export for {input_file_path}...")

    os.makedirs(output_dir, exist_ok=True)
    print(f"Output directory '{output_dir}' ensured.")

    extracted_file_paths = []
    segment_count = 0
    current_position_ms = 0

    try:
        audio = AudioSegment.from_file(input_file_path)
        total_duration_ms = len(audio)
        print(f"Input file loaded. Total duration: {total_duration_ms} ms")

        # 6. Implement a loop that iterates through the loaded audio
        while current_position_ms < total_duration_ms - min_duration_ms:
            # a. Randomly select a segment duration
            # Ensure the duration doesn't exceed the remaining audio length
            effective_max_duration_ms = min(max_duration_ms, total_duration_ms - current_position_ms)

            if effective_max_duration_ms < min_duration_ms:
                # Not enough audio left for a full min_duration_ms segment, break
                break

            segment_duration = random.randint(min_duration_ms, effective_max_duration_ms)

            segment_start_ms = current_position_ms
            segment_end_ms = segment_start_ms + segment_duration

            # c. Extract the segment
            extracted_segment = audio[segment_start_ms:segment_end_ms]

            if len(extracted_segment) < min_duration_ms:
                # If the extracted segment is too short (e.g., at the very end of the audio),
                # skip or adjust. Here, we break.
                print(f"Skipping small remaining segment of {len(extracted_segment)} ms.")
                break

            # d. Resample the extracted segment to target_sample_rate
            resampled_segment = extracted_segment.set_frame_rate(target_sample_rate)

            # e. Construct an output filename
            segment_count += 1
            output_file_name = f"segment_{segment_count:04d}.wav"
            output_file_path = os.path.join(output_dir, output_file_name)

            # f. Export the resampled segment
            resampled_segment.export(output_file_path, format="wav")
            print(f"Exported '{output_file_name}' (duration: {len(resampled_segment)} ms) to {output_file_path}")

            # g. Add the output_file_path to the extracted_file_paths list
            extracted_file_paths.append(output_file_path)

            # h. Adjust the loop's starting point
            current_position_ms = segment_end_ms # Move to the end of the extracted segment

    except Exception as e:
        print(f"An error occurred during audio segmentation: {e}")

    print(f"Finished processing. Total {segment_count} segments extracted.")
    return extracted_file_paths



# Assuming 'video_file_path' is available from previous steps (e.g., 'downloaded_video.mp4')
# If not, you might need to re-assign it or make sure the file exists.
input_video = r"D:\Transformers\Transcribtion\scripts\Audio\output.wav" # Use the path of the downloaded YouTube video

# Define the output directory for the segments
output_segments_directory = 'segments'

print(f"Using input file: {input_video}")
print(f"Segments will be saved to: {output_segments_directory}")

if os.path.exists(input_video):
    print("Input video file found. Proceeding with segmentation.")
    # Call the segmentation function
    generated_segments = segment_and_export_audio(
        input_video,
        min_duration_ms=3000,   # Minimum segment duration (4 seconds)
        max_duration_ms=4000,   # Maximum segment duration (6 seconds)
        target_sample_rate=16000, # Target sample rate
        output_dir=output_segments_directory
    )
    print("\n--- Segmentation Complete ---")
    print(f"Total {len(generated_segments)} segments generated.")
    print("List of generated segment files:")
    for segment_path in generated_segments:
        print(f"- {segment_path}")
else:
    print(f"Error: Input file '{input_video}' not found. Please ensure the video was downloaded successfully.")
