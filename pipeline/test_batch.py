import pandas as pd
import numpy as np
import json

from pipeline.main import CyberDefensePipeline

# Load dataset
df = pd.read_csv(
    "data/raw/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
)

# Clean dataset
df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna().drop_duplicates()

# Select multiple events
normal = df[df[" Label"] == "BENIGN"].head(2)
attacks = df[df[" Label"] == "DDoS"].head(3)

# Combine events
batch = pd.concat([normal, attacks])

# Convert rows into dictionaries
events = batch.drop(columns=[" Label"]).to_dict(
    orient="records"
)

# Initialize pipeline
pipeline = CyberDefensePipeline()

# Process batch
result = pipeline.process_batch(events)

# Display results
print(json.dumps(result, indent=4))
