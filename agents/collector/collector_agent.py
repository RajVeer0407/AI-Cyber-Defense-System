from datetime import datetime


class CollectorAgent:

    def __init__(self):
        print("Collector Agent initialized!")

    def collect(self, event):
        """
        Collect a raw security event and
        attach a collection timestamp.
        """

        collected_event = {
            "timestamp": datetime.utcnow().isoformat(),
            "data": event
        }

        return collected_event
