from datetime import datetime, timezone
from uuid import uuid4


class CorrelationAgent:

    def __init__(self, window_seconds=60):
        self.window_seconds = window_seconds
        print("Correlation Agent initialized!")

    def correlate(self, events):

        groups = {}

        # Group threats by source IP
        for event in events:

            if event.get("status") != "THREAT":
                continue

            source = event.get("source_ip")

            # Keep unknown sources separate
            key = source or str(uuid4())

            groups.setdefault(key, []).append(event)

        incidents = []

        # Apply time-window correlation
        for source_events in groups.values():

            ordered = sorted(
                source_events,
                key=lambda e: datetime.fromisoformat(
                    e["timestamp"]
                )
            )

            current = []
            start_time = None

            for event in ordered:

                event_time = datetime.fromisoformat(
                    event["timestamp"]
                )

                if current and (
                    event_time - start_time
                ).total_seconds() > self.window_seconds:

                    incidents.append(
                        self.create_incident(current)
                    )

                    current = []

                if not current:
                    start_time = event_time

                current.append(event)

            if current:
                incidents.append(
                    self.create_incident(current)
                )

        return incidents

    def create_incident(self, events):

        return {
            "incident_id": str(uuid4()),
            "source_ip": events[0].get("source_ip"),
            "first_seen": events[0]["timestamp"],
            "last_seen": events[-1]["timestamp"],
            "event_count": len(events),
            "threat_types": sorted({
                event["label"] for event in events
            }),
            "events": events
        }
