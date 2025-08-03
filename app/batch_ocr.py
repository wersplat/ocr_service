# app/batch_ocr.py
from supabase_client import get_pending_matches, update_match_result
from ocr import run_ocr
from utils import parse_match_summary
import requests
import io

def run_batch():
    matches = get_pending_matches()
    for match in matches:
        image_url = match['boxscore_url']
        match_id = match['id']

        print(f"Processing match {match_id}")

        img_data = requests.get(image_url).content
        ocr_results = run_ocr(io.BytesIO(img_data))
        summary = parse_match_summary(ocr_results)

        update_match_result(match_id, summary)

if __name__ == "__main__":
    run_batch()
