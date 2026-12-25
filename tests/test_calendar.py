import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from social_calendar import build_calendar, to_csv, to_markdown

def test_thirty_days():
    rows = build_calendar("caterer", "Rajkot")
    assert len(rows) == 30
    assert all(r["hook"] for r in rows)

def test_unknown_business_falls_back():
    rows = build_calendar("spaceship", "Surat", days=7)
    assert len(rows) == 7

def test_outputs():
    rows = build_calendar("salon", "Rajkot", days=7)
    assert "| Day |" in to_markdown(rows, "salon", "Rajkot")
    assert to_csv(rows).startswith("day,weekday")
