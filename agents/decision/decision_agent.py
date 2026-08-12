class DecisionAgent:

    def __init__(self):
        print("Decision Agent initialized!")

    def decide(self, incident):
        """
        Evaluate a correlated incident
        and decide its risk level and action.
        """

        event_count = incident.get("event_count", 0)
        threat_types = incident.get("threat_types", [])

        # Calculate a simple risk score
        risk_score = 0

        if "DDoS" in threat_types:
            risk_score += 60

        if "PortScan" in threat_types:
            risk_score += 20

        if event_count >= 3:
            risk_score += 20

        # Keep score within 0-100
        risk_score = min(risk_score, 100)

        # Decide severity
        if risk_score >= 80:
            severity = "CRITICAL"
            action = "ISOLATE_SOURCE"
        elif risk_score >= 50:
            severity = "HIGH"
            action = "ALERT_SECURITY_TEAM"
        elif risk_score >= 20:
            severity = "MEDIUM"
            action = "MONITOR"
        else:
            severity = "LOW"
            action = "NO_ACTION"

        return {
            "risk_score": risk_score,
            "severity": severity,
            "recommended_action": action
        }
