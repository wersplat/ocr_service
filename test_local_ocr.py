from app.ocr import run_ocr
from app.utils import parse_match_summary
import json
import os

def test_local_image(image_path):
    print(f"\n🔍 Testing: {image_path}")

    with open(image_path, "rb") as f:
        ocr_output = run_ocr(f)

    print("\n📋 OCR Raw Results:")
    for _, text, conf in ocr_output:
        print(f"  {text:<40} | Confidence: {conf:.2f}")

    # Convert tuple results to dicts for parser
    ocr_results = [{"text": text, "confidence": conf} for _, text, conf in ocr_output]

    parsed = parse_match_summary(ocr_results)

    print("\n✅ Parsed Match Summary:")
    print(json.dumps(parsed, indent=2))


def test_directory(path="test_data"):
    print(f"\n🧪 Scanning directory: {path}")
    for filename in os.listdir(path):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            test_local_image(os.path.join(path, filename))


if __name__ == "__main__":
    import sys

    if len(sys.argv) == 2:
        test_local_image(sys.argv[1])
    else:
        test_directory()
