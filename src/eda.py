import matplotlib.pyplot as plt
import seaborn as sns

def summary_stats(df):
    print(df.describe(include="all"))

def plot_age_distribution(df):
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Age"], kde=True)
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()
