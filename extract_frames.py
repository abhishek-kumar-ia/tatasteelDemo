"""
Extract all frames from a video file and save them as images.
Usage: python extract_frames.py [video_path] [output_folder]
"""

import argparse
import os
import sys

try:
    import cv2
except ImportError:
    print("Please install opencv-python: pip install opencv-python")
    sys.exit(1)


def extract_frames(video_path: str, output_folder: str = "frames", image_format: str = "png") -> None:
    """
    Extract every frame from the video and save to output_folder.
    
    Args:
        video_path: Path to the input video file (e.g. test_video.mp4)
        output_folder: Folder where frame images will be saved (default: frames)
        image_format: Image format for saved frames - 'png' or 'jpg' (default: png)
    """
    if not os.path.isfile(video_path):
        print(f"Error: Video file not found: {video_path}")
        sys.exit(1)

    os.makedirs(output_folder, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video: {video_path}")
        sys.exit(1)

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    print(f"Video: {video_path}")
    print(f"Total frames: {total_frames} | FPS: {fps:.2f}")
    print(f"Saving frames to: {output_folder}/")
    print("-" * 50)

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Pad frame number so files sort correctly (e.g. frame_000001.png)
        filename = f"frame_{frame_count:06d}.{image_format}"
        filepath = os.path.join(output_folder, filename)
        cv2.imwrite(filepath, frame)
        frame_count += 1

        if frame_count % 100 == 0 or frame_count == total_frames:
            print(f"Saved {frame_count}/{total_frames} frames")

    cap.release()
    print("-" * 50)
    print(f"Done! Extracted {frame_count} frames to '{output_folder}/'")


def main():
    parser = argparse.ArgumentParser(description="Extract all frames from a video")
    parser.add_argument(
        "video",
        nargs="?",
        default="test_video.mp4",
        help="Path to video file (default: test_video.mp4)",
    )
    parser.add_argument(
        "-o", "--output",
        default="frames",
        help="Output folder for frames (default: frames)",
    )
    parser.add_argument(
        "-f", "--format",
        choices=["png", "jpg"],
        default="png",
        help="Image format: png or jpg (default: png)",
    )
    args = parser.parse_args()

    extract_frames(args.video, args.output, args.format)


if __name__ == "__main__":
    main()
