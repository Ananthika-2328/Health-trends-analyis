import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Function to generate random dates
def random_date(start, end):
    return start + timedelta(
        seconds=np.random.randint(0, int((end - start).total_seconds()))
    )

# Generate sample patient data
def generate_patient_data(n=1000):
    np.random.seed(42)

    names = ["John", "Emma", "Liam", "Sophia", "Olivia", "Noah", "Ava", "Mason", "Mia", "Lucas"]
    conditions = ["Diabetes", "Hypertension", "Heart Disease", "Asthma", "None"]

    data = {
        "Patient_ID": range(1, n + 1),
        "Name": np.random.choice(names, n),
        "Age": np.random.randint(1, 90, n),
        "Sex": np.random.choice(["Male", "Female"], n),
        "Condition": np.random.choice(conditions, n),
        "Visit_Date": [
            random_date(datetime(2020, 1, 1), datetime(2024, 12, 31)).strftime("%Y-%m-%d")
            for _ in range(n)
        ],
        "Cost": np.random.randint(200, 20000, n),
    }

    df = pd.DataFrame(data)
    return df


if __name__ == "__main__":
    df = generate_patient_data(1000)

    # Build correct output path
    output_path = os.path.join(os.path.dirname(__file__), "..", "data", "patients_sample.csv")

    # Normalize path
    output_path = os.path.abspath(output_path)

    # Ensure data folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save file
    df.to_csv(output_path, index=False)

    print(f"Saved CSV successfully at: {output_path}")
