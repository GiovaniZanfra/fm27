"""The manager's attributes are weighted per position and compared only with players of that position."""
import json

import pandas as pd
import pytest

from fm27.managers import GROUP_OF, POSITION_GROUPS, PROFILES_FILE, load_profile
from fm27.overrides import build_overrides, effective_config
from fm27.roles import ROLE_DEFINITIONS
from fm27.team_optimizer import PositionRequirement, TeamOptimizer, load_scoring

DC = PositionRequirement("DC", "Centre_Back")
ST = PositionRequirement("ST", "Centre_Forward")


def optimizer(profile):
    names = ["Back A", "Back B", "Forward", "Unknown"]
    scores = pd.DataFrame({"Name": names, "Centre_Back_Score": 12.0, "Centre_Forward_Score": 12.0,
                           "Heading_Attr": [16.0, 14.0, 6.0, None], "Pace_Attr": [10.0, 12.0, 15.0, None]})
    positions = pd.DataFrame({"Name": names, "DC": [True, True, False, True], "ST": [False, True, True, False]})
    return TeamOptimizer(scores, positions, [], manager_profile=profile)


def test_compares_with_the_position_average_and_uses_the_slot_weights():
    opt = optimizer({"DC": {"Heading": 0.1}, "ST": {"Pace": 0.2}})
    assert opt.components("Back A", DC)["manager"] == {"Heading": pytest.approx(0.1)}  # DC average is 15
    b = opt.components("Back B", DC)
    assert b["manager"] == {"Heading": pytest.approx(-0.1)}
    assert b["total"] == pytest.approx(11.9)
    assert opt.components("Back B", ST)["manager"] == {"Pace": pytest.approx(-0.3)}  # ST average is 13.5


def test_missing_value_is_neutral_and_missing_column_is_an_error():
    assert optimizer({"DC": {"Heading": 0.1}}).components("Unknown", DC)["manager"] == {"Heading": 0.0}
    with pytest.raises(ValueError, match="Vision"):
        optimizer({"DC": {"Vision": 0.1}})


def test_every_manager_has_two_or_three_known_attributes_in_every_position():
    known = {a for _, t1, t2 in ROLE_DEFINITIONS for a in (*t1, *t2)} | {"Leadership"}
    profiles = json.loads(PROFILES_FILE.read_text(encoding="utf-8"))
    assert set(profiles) == {"giovani", "keller", "duarte", "casca"}
    for profile in profiles.values():
        assert set(profile) == set(POSITION_GROUPS)
        for attrs in profile.values():
            assert 2 <= len(attrs) <= 3 and set(attrs) <= known
    assert set(GROUP_OF) == set("GK DR DC DL WBR DM WBL MR MC ML AMR AMC AML ST".split())


def test_weight_scales_and_no_mult_drops_the_profile():
    assert load_profile("keller", 2)["DC"]["Pace"] == pytest.approx(2 * load_profile("keller")["DC"]["Pace"])
    assert load_profile("keller", 0) == load_profile(None) == {}
    with pytest.raises(ValueError, match="Unknown manager"):
        load_profile("mourinho")
    base = {"manager": "keller", "multipliers": {"Av Rat": 0.1}}
    assert effective_config(base, build_overrides(["manager_weight=2"]))["manager_weight"] == 2
    cleared = effective_config(base, build_overrides(no_mult=True))
    assert "manager" not in cleared and cleared["multipliers"] == {}


def test_load_scoring_reads_raw_attributes_with_scouting_ranges(tmp_path, monkeypatch):
    interim, scores = tmp_path / "data/t/interim", tmp_path / "data/t/scores"
    interim.mkdir(parents=True)
    scores.mkdir()
    attrs = {a for g in load_profile("casca").values() for a in g}
    attr, weight = next(iter(load_profile("casca")["DC"].items()))
    pd.DataFrame({"Name": ["A", "B"], **{a: ["10", "10"] for a in attrs}, attr: ["14-16", "11"]}).to_csv(
        interim / "attributes.csv", index=False)
    pd.DataFrame({"Name": ["A", "B"], **{p: [True, True] for p in GROUP_OF}}).to_csv(interim / "positions.csv", index=False)
    pd.DataFrame({"Name": ["A", "B"], "Centre_Back_Score": [12.0, 12.0]}).to_csv(scores / "t_scores.csv", index=False)
    monkeypatch.chdir(tmp_path)
    s, p, settings, reqs = load_scoring("t", {"manager": "casca", "formation": [{"position": "DC", "role": "Centre_Back"}]})
    c = TeamOptimizer(s, p, [], **settings).components("A", reqs[0])
    assert c["manager"][attr] == pytest.approx(weight * 2)  # 15 against an average of 13
