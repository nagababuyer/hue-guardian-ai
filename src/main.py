import asyncio
from fastapi import FastAPI
from dotenv import load_dotenv
from src.hue_client import HueBridgeClient
from src.behavioral_twin import BehavioralTwin
from src.deterrence_engine import DeterrenceEngine, SecurityEvent

load_dotenv()
app = FastAPI(title="Hue Guardian AI")

hue_client = HueBridgeClient()
twin = BehavioralTwin()
engine = DeterrenceEngine(hue_client)


@app.get("/twin/simulate")
def simulate_away_mode(start_room: str = "bedroom", steps: int = 5):
    return {"mode": "Away Behavioral Twin", "schedule": twin.simulate_sequence(start_room, steps)}


@app.post("/security/event")
async def process_security_event(event: SecurityEvent):
    return await engine.evaluate_and_act(event)


async def run_local_demo():
    print("\n--- 1. Behavioral Twin Simulation (Away Mode) ---")
    for step in twin.simulate_sequence("bedroom", steps=4):
        print(step)

    print("\n--- 2. Stage 1 Loitering Deterrence ---")
    res1 = await engine.evaluate_and_act(
        SecurityEvent(
            detected_class="person_unknown",
            confidence=0.82,
            dwell_time_sec=12,
            contact_tripped=False,
            is_away_or_night=True
        )
    )
    print(res1)

    print("\n--- 3. Pet False-Alarm Filtering ---")
    res2 = await engine.evaluate_and_act(
        SecurityEvent(
            detected_class="pet",
            confidence=0.95,
            dwell_time_sec=30,
            contact_tripped=False,
            is_away_or_night=True
        )
    )
    print(res2)


if __name__ == "__main__":
    asyncio.run(run_local_demo())
