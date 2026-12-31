class ResponseAgent:

    def __init__(self, dry_run=True):
        self.dry_run = dry_run
        print("Response Agent initialized!")

    def respond(self, decision):

        action = decision["recommended_action"]
        severity = decision["severity"]
        risk_score = decision["risk_score"]

        if self.dry_run:
            status = "SIMULATED"
            print(f"DRY RUN: Would execute action -> {action}")

        else:
            status = "NOT_IMPLEMENTED"
            print(f"WARNING: Real execution unavailable -> {action}")

        return {
            "action": action,
            "severity": severity,
            "risk_score": risk_score,
            "status": status
        }
