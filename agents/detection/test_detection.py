import pandas as pd
from agents.detection.detection_agent import DetectionAgent

# Real CIC-IDS2017 CSV
file_path = "data/raw/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"

df = pd.read_csv(file_path)

# Same cleaning used during training
df.replace([float("inf"), float("-inf")], pd.NA, inplace=True)
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

# Original label for verification

# Remove label before prediction
X = df.drop(columns=[" Label"])

# Take one real network-flow
sample = X.loc[df[" Label"] == "DDoS"].iloc[[0]]
actual_label = "DDoS"

# Start Detection Agent
agent = DetectionAgent()

# Get structured prediction
result = agent.predict(sample)

print("Actual Label:", actual_label)
print("Predicted:", result["label"])
print("Status:", result["status"])
print("Confidence:", result["confidence"])
