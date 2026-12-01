import random
from typing import Dict, List


class BehavioralTwin:
    """Learns household room-to-room transition probabilities for Away Mode."""

    def __init__(self):
        self.rooms = ["bedroom", "hallway", "bathroom", "kitchen", "living_room", "off"]
        self.transition_matrix: Dict[str, List[float]] = {
            "bedroom":     [0.20, 0.55, 0.05, 0.15, 0.05, 0.00],
            "hallway":     [0.20, 0.05, 0.30, 0.25, 0.20, 0.00],
            "bathroom":    [0.45, 0.45, 0.05, 0.05, 0.00, 0.00],
            "kitchen":     [0.05, 0.25, 0.05, 0.30, 0.35, 0.00],
            "living_room": [0.15, 0.20, 0.05, 0.15, 0.30, 0.15],
            "off":         [0.35, 0.15, 0.00, 0.25, 0.25, 0.00],
        }

    def next_room(self, current_room: str) -> str:
        probs = self.transition_matrix.get(current_room, self.transition_matrix["off"])
        return random.choices(self.rooms, weights=probs, k=1)[0]

    def simulate_sequence(self, start_room: str = "bedroom", steps: int = 6) -> List[Dict]:
        sequence = []
        current = start_room
        for step in range(steps):
            current = self.next_room(current)
            dwell_sec = random.randint(45, 300) if current != "off" else random.randint(600, 1800)
            brightness = random.randint(35, 85) if current != "bathroom" else 40
            sequence.append({
                "step": step + 1,
                "active_room": current,
                "brightness_pct": 0 if current == "off" else brightness,
                "estimated_dwell_sec": dwell_sec
            })
        return sequence
