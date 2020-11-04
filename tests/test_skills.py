from screener.skills import extract_skills, skill_overlap

def test_extract():
    assert "python" in extract_skills("I use Python and Docker")

def test_overlap():
    assert skill_overlap(["python", "aws"], ["python"]) == 0.5
