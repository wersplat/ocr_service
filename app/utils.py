import re

def extract_score_lines(ocr_results):
    """
    Filters OCR output to lines that look like team name + score.
    """
    lines = [entry[1] for entry in ocr_results]
    candidates = []

    for text in lines:
        match = re.match(r"(.+?)\s+(\d{1,3})$", text.strip())
        if match:
            team, score = match.groups()
            candidates.append((team.strip(), int(score)))

    return candidates[:2]  # return first two detected score lines

def parse_match_summary(ocr_results):
    """
    Parses EasyOCR output into a match summary object.
    """
    teams = extract_score_lines(ocr_results)

    if len(teams) < 2:
        return {
            "error": "Could not find two valid score lines",
            "team_a": None,
            "team_b": None,
            "score_a": None,
            "score_b": None,
            "winner": None
        }

    (team_a, score_a), (team_b, score_b) = teams
    winner = team_a if score_a > score_b else team_b

    return {
        "team_a": team_a,
        "team_b": team_b,
        "score_a": score_a,
        "score_b": score_b,
        "winner": winner
    }
