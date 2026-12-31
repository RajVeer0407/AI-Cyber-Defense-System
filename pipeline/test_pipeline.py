import pandas as pd
import numpy as np

from pipeline.main import CyberDefensePipeline

# Load dataset
df = pd.read_csv(
    "data/raw/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
)

# Clean dataset
df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna().drop_duplicates()

# Initialize pipeline
pipeline = CyberDefensePipeline()

# Test both traffic types
for label in ["BENIGN", "DDoS"]:

    sample = df[df[" Label"] == label].iloc[0]

    event = sample.drop(" Label").to_dict()

    result = pipeline.process(event)

    print("\nActual Label:", label)
    print("Pipeline Output:", result)
