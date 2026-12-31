class CorrelationAgent:

    def __init__(self):
        print("Correlation Agent initialized!")

    def correlate(self, events):
        """
        Group related security events into incidents.
        """

        if not events:
            return []

        incidents = []

        # Simple rule-based correlation for now
        current_incident = {
            "events": [],
            "event_count": 0,
            "threat_types": set()
        }

        for event in events:
            current_incident["events"].append(event)
            current_incident["event_count"] += 1

            if "label" in event:
                current_incident["threat_types"].add(
                    event["label"]
                )

        current_incident["threat_types"] = list(
            current_incident["threat_types"]
        )

        incidents.append(current_incident)

        return incidents
