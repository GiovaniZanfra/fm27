"""Per-position attribute profiles of the managers (manager_profiles.json).

A weight is slot points per attribute point above the average of the squad players who can play that
position group. Comparing inside the group keeps a manager from favouring a position (Giovani and
midfielders, Casca and centre-backs) just because its players are naturally high in his attributes."""
import json
from pathlib import Path

PROFILES_FILE = Path(__file__).with_name("manager_profiles.json")

POSITION_GROUPS = {
    "GK": ("GK",),
    "DC": ("DC",),
    "FB": ("DL", "DR", "WBL", "WBR"),
    "DM": ("DM",),
    "MC": ("MC",),
    "AMC": ("AMC",),
    "W": ("ML", "MR", "AML", "AMR"),
    "ST": ("ST",),
}
GROUP_OF = {pos: group for group, positions in POSITION_GROUPS.items() for pos in positions}


def load_profile(manager, scale=1.0):
    """{group: {attribute: weight}} of `manager` with every weight times `scale`; {} without a manager."""
    if not manager or not scale:
        return {}
    profiles = json.loads(PROFILES_FILE.read_text(encoding="utf-8"))
    if manager not in profiles:
        raise ValueError(f"Unknown manager '{manager}' in the config; use one of: {', '.join(profiles)}")
    return {group: {attr: w * scale for attr, w in attrs.items()} for group, attrs in profiles[manager].items()}
