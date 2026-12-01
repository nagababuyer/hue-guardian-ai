# Hue Guardian AI — Solution Architecture & Use Cases

## 1. System Architecture Diagram

```mermaid
flowchart TD
    subgraph Edge["Home Local Network (Edge Layer)"]
        CAM["Hue Secure Cameras\n(On-Camera NPU CV)"]
        CNT["Door/Window Contact Sensors"]
        RF["MotionAware Bulbs\n(Zigbee / Thread RSSI & LQI)"]

        CAM --> FUSION["Sensor Fusion Engine\n(Hue Bridge Pro)"]
        CNT --> FUSION
        RF --> FUSION

        FUSION --> TWIN["Behavioral Twin Runtime\n(Markov / Sequence Model)"]
        FUSION --> DET["Deterrence State Machine\n(Stages 1–3 & Life Safety)"]

        TWIN --> API["Local Hue CLIP API v2 Actuator"]
        DET --> API
    end

    subgraph Cloud["Signify Cloud (Optional Sync)"]
        TEL["Anonymized State Telemetry"] --> FS["Feature Store"]
        FS --> TRAIN["Sequence Model Trainer"]
        TRAIN -->|Signed Model OTA| TWIN
    end

    API -.->|Metadata Only| TEL
```

## 2. Core Use Cases
1. **Vacation Behavioral Twin:** Replays learned room-to-room transition sequences (`bedroom -> hallway -> bathroom`) rather than predictable static timers.
2. **Proactive Intruder Escalation:**
   - **Stage 1 (Loitering >10s):** Simulates a human waking up inside (`upstairs_bedroom` -> `stairwell`).
   - **Stage 2 (Approach >20s):** Snaps outdoor floodlights and foyer to 100% cool white.
   - **Stage 3 (Contact Tripped):** Activates full indoor/outdoor emergency strobe beacon.
3. **Pet False-Alarm Filtering:** Combines camera object detection with RF motion to trigger a 5% amber nightlight instead of a security alarm.
4. **Emergency Evacuation Guidance:** Illuminates high-contrast cool-white exit paths when smoke/CO alarms trigger.
