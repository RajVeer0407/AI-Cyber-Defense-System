from agents.collector.collector_agent import CollectorAgent
from agents.detection.detection_agent import DetectionAgent
from agents.correlation.correlation_agent import CorrelationAgent
from agents.decision.decision_agent import DecisionAgent
from agents.response.response_agent import ResponseAgent


class CyberDefensePipeline:

    def __init__(self):
        print("Initializing Cyber Defense Pipeline...")

        self.collector = CollectorAgent()
        self.detection = DetectionAgent()
        self.correlation = CorrelationAgent()
        self.decision = DecisionAgent()
        self.response = ResponseAgent(dry_run=True)

        print("Cyber Defense Pipeline initialized!")

    def process(self, event):
        """
        Process one security event through all agents.
        """

        # 1. Collect
        collected = self.collector.collect(event)

        # 2. Extract data for detection
        detection_input = collected["data"]

        # Detection Agent currently expects
        # the trained ML feature format.
        detection_result = self.detection.predict(detection_input)

        # 3. Correlation
        incident = self.correlation.correlate(
            [detection_result]
        )[0]

        # 4. Decision
        decision = self.decision.decide(incident)

        # 5. Response
        response = self.response.respond(decision)

        return {
            "collected_event": collected,
            "detection": detection_result,
            "incident": incident,
            "decision": decision,
            "response": response
        }
