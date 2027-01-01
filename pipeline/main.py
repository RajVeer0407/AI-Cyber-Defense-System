import pandas as pd

from agents.collector.collector_agent import CollectorAgent
from agents.detection.detection_agent import DetectionAgent
from agents.correlation.correlation_agent import CorrelationAgent
from agents.decision.decision_agent import DecisionAgent
from agents.response.response_agent import ResponseAgent
from database.incident_store import IncidentStore


class CyberDefensePipeline:

    def __init__(self, db_path=None):

        self.collector = CollectorAgent()
        self.detection = DetectionAgent()
        self.correlation = CorrelationAgent(window_seconds=60)
        self.decision = DecisionAgent()
        self.response = ResponseAgent(dry_run=True)
        self.store = IncidentStore(db_path=db_path)

        print("Cyber Defense Pipeline initialized!")

    def detect_event(self, event, metadata=None):

        # Collect network event
        collected = self.collector.collect(event, metadata)

        # Convert network features into DataFrame
        features = pd.DataFrame([collected["data"]])

        # Detect threat using ML model
        detection = self.detection.predict(features)

        # Attach network metadata
        detection.update({
            "event_id": collected["event_id"],
            "timestamp": collected["timestamp"],
            "source_ip": collected["source_ip"],
            "destination_ip": collected["destination_ip"]
        })

        return detection

    def handle_incidents(self, threats):

        # Correlate detected threats
        incidents = self.correlation.correlate(threats)

        results = []

        for incident in incidents:

            # Calculate risk and recommend action
            decision = self.decision.decide(incident)

            # Simulate security response
            response = self.response.respond(decision)

            result = {
                "incident": incident,
                "decision": decision,
                "response": response
            }

            # Save incident in SQLite database
            self.store.save_incident(result)

            results.append(result)

        return results

    def process(self, event, metadata=None):

        # Process single network event
        detection = self.detect_event(event, metadata)

        threats = []

        if detection["status"] == "THREAT":
            threats.append(detection)

        return {
            "timestamp": detection["timestamp"],
            "detection": detection,
            "results": self.handle_incidents(threats)
        }

    def process_batch(self, events):

        detections = []
        threats = []

        # Process multiple network events
        for event in events:

            if "features" in event:
                features = event["features"]
                metadata = event.get("metadata")
            else:
                features = event
                metadata = None

            detection = self.detect_event(features, metadata)

            detections.append(detection)

            if detection["status"] == "THREAT":
                threats.append(detection)

        return {
            "total_events": len(detections),
            "total_threats": len(threats),
            "normal_events": len(detections) - len(threats),
            "detections": detections,
            "results": self.handle_incidents(threats)
        }