import csv
from pathlib import Path

from facedetect.detect import (
    load_detector,
    detect_objects,
    write_detections_csv,
)

ROOT = Path(__file__).resolve().parent
PROVIDED = ROOT / "provided"

def main():
    with open(
        PROVIDED / "scenes.csv", newline="", encoding="utf-8"
    ) as file:
        # An image may have several annotations; process each filename once.
        filenames = sorted({
            row["filename"] for row in csv.DictReader(file)
        })

    if not filenames:
        raise RuntimeError("the scene manifest contains no filenames.")

    model = load_detector()
    rows = []

    for filename in filenames:
        image_path = PROVIDED / "scenes" / filename
        detections = detect_objects(model, image_path)

        for detection in detections:
            #Flatten the box tuple into the CSV's four coordinate columns.
            x1, y1, x2, y2 = detection["box"]

            rows.append({
                "filename": filename,
                "label": detection["label"],
                "score": detection["score"],
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,
            })

        print(f"{filename}: {len(detections)} detections")

    output_path = ROOT / "detections.csv"
    write_detections_csv(rows, output_path)

    print(f"Processed {len(filenames)} scenes.")
    print(f"Wrote {len(rows)} detections to {output_path}")

if __name__ == "__main__":
    main()