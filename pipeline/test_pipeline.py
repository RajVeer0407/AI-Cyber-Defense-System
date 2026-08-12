import pandas as pd

from agents.collector.collector_agent import CollectorAgent
from agents.detection.detection_agent import DetectionAgent
from agents.correlation.correlation_agent import CorrelationAgent
from agents.decision.decision_agent import DecisionAgent
from agents.response.response_agent import ResponseAgent


# Load real CIC-IDS2017 data
file_path = (
    "data/raw/MachineLearningCVE/"
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
)

df = pd.read_csv(file_path)

# Same cleaning used during model training
df.replace([float("inf"), float("-inf")], pd.NA, inplace=True)
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

# Select one real DDoS flow
ddos_row = df.loc[df[" Label"] == "DDoS"].iloc[0]

# Keep only the 78 model features
features = df.drop(columns=[" Label"])

sample = features.loc[[ddos_row.name]]


# Initialize all agents
collector = CollectorAgent()
detection = DetectionAgent()
correlation = CorrelationAgent()
decision = DecisionAgent()
response = ResponseAgent(dry_run=True)


# 1. Collector
collected = collector.collect(
    sample.iloc[0].to_dict()
)

# 2. Detection
detection_result = detection.predict(sample)


# 3. Correlation
incident = correlation.correlate(
    [detection_result]
)[0]


# 4. Decision
decision_result = decision.decide(incident)


# 5. Response
response_result = response.respond(decision_result)


print("\n========== PIPELINE RESULT ==========")
print("Actual Label:", ddos_row[" Label"])
print("Detection:", detection_result)
print("Incident:", incident)
print("Decision:", decision_result)
print("Response:", response_result)
