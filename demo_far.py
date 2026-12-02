import csv
from pathlib import Path

import numpy as np
from PIL import Image

from facedetect.app import process
from facedetect.faces import load_face_detector, detect_faces

ROOT = Path(__file__).resolve().parent
PROVIDED = ROOT / "provided"


def main():
    with open(PROVIDED / "faces.csv", newline="", encoding="utf-8") as file:
        far_rows = [
            row for row in csv.DictReader(file)
            if row["group"] == "far"
        ]

    detector = load_face_detector()

    try:
        # Find a genuine miss rather than assuming a particular image fails.
        for row in far_rows:
            image_path = PROVIDED / "faces" / row["filename"]
            faces = detect_faces(detector, image_path)

            if not faces:
                break
        else:
            raise RuntimeError("No far-group miss found in this run.")
    finally:
        detector.close()

    image = np.asarray(Image.open(image_path).convert("RGB"))
    output, report = process(image, faces, mode="blur")

    output_path = ROOT / "demo_far.png"
    Image.fromarray(output).save(output_path)

    print(f"Source image: {image_path}")
    print(f"Report: {report}")
    print(f"Saved output: {output_path}")


if __name__ == "__main__":
    main()