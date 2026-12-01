import asyncio
from src.hue_client import HueBridgeClient
from src.deterrence_engine import DeterrenceEngine, SecurityEvent


def test_pet_suppression():
    engine = DeterrenceEngine(HueBridgeClient())
    event = SecurityEvent(
        detected_class="pet",
        confidence=0.95,
        dwell_time_sec=20,
        contact_tripped=False,
        is_away_or_night=True
    )
    result = asyncio.run(engine.evaluate_and_act(event))
    assert result["stage"] == 0


def test_stage_3_forced_entry():
    engine = DeterrenceEngine(HueBridgeClient())
    event = SecurityEvent(
        detected_class="person_unknown",
        confidence=0.90,
        dwell_time_sec=5,
        contact_tripped=True,
        is_away_or_night=True
    )
    result = asyncio.run(engine.evaluate_and_act(event))
    assert result["stage"] == 3
