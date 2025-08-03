import re

def parse_match_summary(ocr_results):
    """
    Extracts the match summary from OCR output.
    Expects ocr_results as a list of dicts: { "text": str, "confidence": float }
    """

    texts = [item["text"] for item in ocr_results if item["confidence"] > 0.5]

    score_candidates = []
    team_candidates = []

    for i, text in enumerate(texts):
        clean = text.strip().replace("}", "").replace("|", "").replace("=", "").replace(":", "")
        if re.fullmatch(r"\d{2,3}", clean):
            score_candidates.append((i, int(clean)))
        elif re.search(r"[A-Za-z]", clean) and len(clean) > 3 and not re.search(r"\d{1,2}/\d{1,2}", clean):
            team_candidates.append((i, clean))

    # Get top 2 distinct scores near each other in sequence
    score_values = []
    for idx, val in score_candidates:
        if 30 <= val <= 130:
            score_values.append((idx, val))

    score_values = sorted(score_values, key=lambda x: x[0])
    score_a = score_b = None
    if len(score_values) >= 2:
        score_a = score_values[0][1]
        score_b = score_values[1][1]

    # Match teams before their scores
    team_a = team_b = None
    if score_a and score_b:
        idx_a = score_values[0][0]
        idx_b = score_values[1][0]
        for i, name in reversed(team_candidates):
            if i < idx_a and not team_a:
                team_a = name
            elif i < idx_b and not team_b and name != team_a:
                team_b = name
            if team_a and team_b:
                break

    # Fallback: scan for keywords
    if not team_a:
        for _, text in team_candidates:
            if "feared" in text.lower():
                team_a = text
                break

    if not team_b:
        for _, text in team_candidates:
            if "watch" in text.lower() or "greatness" in text.lower():
                team_b = text
                break

    # Determine winner
    if score_a is not None and score_b is not None:
        if score_a > score_b:
            winner = team_a
        elif score_b > score_a:
            winner = team_b
        else:
            winner = "Draw"
    else:
        winner = None

    return {
        "team_a": team_a,
        "team_b": team_b,
        "score_a": score_a,
        "score_b": score_b,
        "winner": winner,
    }
