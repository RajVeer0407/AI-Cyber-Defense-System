import pandas as pd

from agents.collector.collector_agent import CollectorAgent
from agents.detection.detection_agent import DetectionAgent
from agents.correlation.correlation_agent import CorrelationAgent
from agents.decision.decision_agent import DecisionAgent
from agents.response.response_agent import ResponseAgent


class CyberDefensePipeline:

    def process_batch(self, events):

        detections = []
        threats = []

        # 1. Collect and detect multiple events
        for event in events:

            collected = self.collector.collect(event)

            features = pd.DataFrame([collected["data"]])

            detection = self.detection.predict(features)

            detections.append(detection)

            if detection["status"] == "THREAT":
                threats.append(detection)

        # 2. Correlate detected threats
        incidents = self.correlation.correlate(threats)

        results = []

        # 3. Generate decision and response
        for incident in incidents:

            decision = self.decision.decide(incident)

            response = self.response.respond(decision)

            results.append({
                "incident": incident,
                "decision": decision,
                "response": response
            })

        return {
            "total_events": len(detections),
            "total_threats": len(threats),
            "normal_events": len(detections) - len(threats),
            "detections": detections,
            "results": results
        }


    def __init__(self):
        self.collector = CollectorAgent()
        self.detection = DetectionAgent()
        self.correlation = CorrelationAgent()
        self.decision = DecisionAgent()
        self.response = ResponseAgent(dry_run=True)

        print("Cyber Defense Pipeline initialized!")

    def process(self, event):

        # 1. Collect network event
        collected = self.collector.collect(event)

        # 2. Convert collected data into DataFrame
        features = pd.DataFrame([collected["data"]])

        # 3. Detect threat
        detection = self.detection.predict(features)

        # 4. Correlate only threat events
        incidents = []

        if detection["status"] == "THREAT":
            incidents = self.correlation.correlate([detection])

        # 5. Decision and response
        results = []

        for incident in incidents:
            decision = self.decision.decide(incident)
            response = self.response.respond(decision)

            results.append({
                "incident": incident,
                "decision": decision,
                "response": response
            })

        return {
            "timestamp": collected["timestamp"],
            "detection": detection,
            "results": results
        }
