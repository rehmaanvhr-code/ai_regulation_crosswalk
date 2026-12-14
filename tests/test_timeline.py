import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import timeline


def test_high_risk_rules_moved_sixteen_months():
    entries = timeline.load_timeline()["entries"]
    annex3 = [e for e in entries if "Annex III" in e["obligation"]][0]
    assert timeline.months_moved(annex3) == 16


def test_high_risk_rules_not_in_force_in_2026():
    data = timeline.load_timeline()
    names = [e["obligation"] for e in timeline.in_force(data, date(2026, 12, 14))]
    assert not any("Annex III" in n for n in names)
    assert any("General purpose" in n for n in names)


def test_everything_dated_is_in_force_by_2029():
    data = timeline.load_timeline()
    dated = [e for e in data["entries"] if e["current"]]
    assert len(timeline.in_force(data, date(2029, 1, 1))) == len(dated)


def test_aida_has_no_date():
    entries = timeline.load_timeline()["entries"]
    aida = [e for e in entries if e["framework"] == "aida"][0]
    assert timeline.status_on(aida, date(2030, 1, 1)) == "no date"
