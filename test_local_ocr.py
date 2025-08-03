from app.ocr import run_ocr
from app.utils import parse_match_summary
import json

def test_local_image(path):
    with open(path, "rb") as f:
        ocr_results = run_ocr(f)
        parsed = parse_match_summary(ocr_results)

        print("\n📋 OCR Raw Results:")
        for r in ocr_results:
            print(f"- {r[1]} ({round(r[2], 2)} confidence)")

        print("\n✅ Parsed Match Summary:")
        print(json.dumps(parsed, indent=2))

if __name__ == "__main__":
    test_local_image("test_boxscore.jpg")
