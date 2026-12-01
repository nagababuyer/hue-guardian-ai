import asyncio
from pydantic import BaseModel
from src.hue_client import HueBridgeClient


class SecurityEvent(BaseModel):
    detected_class: str       # person_unknown, person_known, pet, smoke_alarm
    confidence: float         # 0.0 to 1.0
    dwell_time_sec: int       # Seconds loitering in zone
    contact_tripped: bool     # Door/window forced open
    is_away_or_night: bool    # Armed state


ROOM_LIGHTS = {
    "upstairs_bedroom": "light-uuid-01",
    "stairwell":        "light-uuid-02",
    "foyer":            "light-uuid-03",
    "outdoor_flood":    "light-uuid-04",
}


class DeterrenceEngine:
    """Executes tiered proactive deterrence based on Edge CV + RF/Contact fusion."""

    def __init__(self, hue: HueBridgeClient):
        self.hue = hue

    async def evaluate_and_act(self, event: SecurityEvent) -> dict:
        if not event.is_away_or_night:
            return {"stage": 0, "action": "System disarmed; no deterrent triggered."}

        # Emergency Life-Safety Override (Smoke / Fire)
        if event.detected_class == "smoke_alarm":
            await self.hue.set_light_state(ROOM_LIGHTS["stairwell"], True, 100, mirek=153)
            await self.hue.set_light_state(ROOM_LIGHTS["foyer"], True, 100, mirek=153)
            return {"stage": "EMERGENCY", "action": "Safe-exit evacuation path illuminated."}

        # Pet False-Alarm Suppression
        if event.detected_class == "pet" and not event.contact_tripped:
            await self.hue.set_light_state(ROOM_LIGHTS["foyer"], True, 5, mirek=450)
            return {"stage": 0, "action": "Pet detected; soft 5% nightlight enabled."}

        # Stage 3: Forced Entry / Contact Tripped
        if event.contact_tripped:
            for light_id in ROOM_LIGHTS.values():
                await self.hue.set_light_state(light_id, True, 100, mirek=153, alert="breathe")
            return {"stage": 3, "action": "Forced entry! Full strobe beacon activated."}

        # Stage 2: Active Approach / High-Confidence Perimeter Threat
        if event.detected_class == "person_unknown" and event.confidence >= 0.85 and event.dwell_time_sec >= 20:
            await self.hue.set_light_state(ROOM_LIGHTS["outdoor_flood"], True, 100, mirek=153)
            await self.hue.set_light_state(ROOM_LIGHTS["foyer"], True, 100, mirek=200)
            return {"stage": 2, "action": "Outdoor floodlights & foyer at 100% cool white."}

        # Stage 1: Perimeter Loitering -> Human Wake-Up Sequence
        if event.detected_class == "person_unknown" and event.confidence >= 0.75 and event.dwell_time_sec >= 10:
            await self.hue.set_light_state(ROOM_LIGHTS["upstairs_bedroom"], True, 45, mirek=370)
            await asyncio.sleep(0.5)
            await self.hue.set_light_state(ROOM_LIGHTS["stairwell"], True, 60, mirek=320)
            return {"stage": 1, "action": "Simulated wake-up sequence (Bedroom -> Stairwell)."}

        return {"stage": 0, "action": "Monitoring; below escalation threshold."}
