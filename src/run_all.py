from modeling import run_classification
from utils import load_data

df = load_data("patients_sample.csv")

features = ["Age", "Sex", "Cost"]
target = "Condition"

run_classification(df, features, target)
