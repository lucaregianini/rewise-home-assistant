"""Constants for Rewise."""

from __future__ import annotations

from datetime import timedelta

DOMAIN = "rewise"
SCAN_INTERVAL = timedelta(seconds=30)
MIN_GAP = 1.1
BUSY_RETRY = 1.2
TIMEOUT = 10
CONF_CODE = "code"
FAN_MODES = ["auto", "low", "medium", "high"]
MIN_TEMP = 17
MAX_TEMP = 30
EXTRA_NAMES = {
    "swingV": "Swing",
    "swingH": "Horizontal swing",
    "turbo": "Turbo",
    "quiet": "Quiet",
    "econo": "Eco",
    "light": "Display light",
    "sleep": "Sleep",
    "clean": "Clean",
    "beep": "Beep",
}


# Every Rewise Air on the A2 firmware advertises model "Rewise Air A2" (A3 boards too, so older
# integrations keep working). From firmware 0.3.6 it also says which board it is ("hw" in mDNS,
# "hardware" in /api/v1/status). A3 boards have "A3-" device IDs.
SUPPORTED_MODELS = ("Rewise Air A2", "Rewise Air A3")


def model_name(hardware: str | None, device_id: str | None = None) -> str:
    """The model shown on the Home Assistant device page."""
    if str(hardware or "").upper() == "A3" or str(device_id or "").startswith("A3-"):
        return "Rewise Air A3"
    return "Rewise Air A2"
