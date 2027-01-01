from datetime import datetime, timezone
from uuid import uuid4


class CollectorAgent:

    def __init__(self):
        print("Collector Agent initialized!")

    def collect(self, event, metadata=None):

        metadata = metadata or {}

        return {
            "event_id": str(uuid4()),

            "timestamp": metadata.get(
                "timestamp",
                datetime.now(timezone.utc).isoformat()
            ),

            "source_ip": metadata.get("source_ip"),

            "destination_ip": metadata.get("destination_ip"),

            "data": event
        }
