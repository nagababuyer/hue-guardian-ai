import os
import httpx
from typing import Dict, Any


class HueBridgeClient:
    """Communicates locally with Philips Hue Bridge Pro via CLIP API v2."""

    def __init__(self):
        self.bridge_ip = os.getenv("HUE_BRIDGE_IP", "192.168.1.50")
        self.app_key = os.getenv("HUE_APP_KEY", "demo-key")
        self.dry_run = os.getenv("DRY_RUN", "true").lower() == "true"
        self.base_url = f"https://{self.bridge_ip}/clip/v2/resource"

    async def set_light_state(
        self,
        light_id: str,
        on: bool,
        brightness: float = 100.0,
        mirek: int = 300,
        alert: str | None = None
    ) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "on": {"on": on},
            "dimming": {"brightness": max(1.0, min(100.0, brightness))},
            "color_temperature": {"mirek": mirek},
        }
        if alert:
            payload["alert"] = {"action": alert}

        if self.dry_run:
            print(f"[HUE DRY-RUN] Light={light_id} | Payload={payload}")
            return {"status": "simulated", "light_id": light_id, "payload": payload}

        headers = {"hue-application-key": self.app_key}
        async with httpx.AsyncClient(verify=False, timeout=3.0) as client:
            resp = await client.put(
                f"{self.base_url}/light/{light_id}",
                json=payload,
                headers=headers
            )
            resp.raise_for_status()
            return resp.json()
