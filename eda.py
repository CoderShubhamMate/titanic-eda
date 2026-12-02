import pandas as pd
import matplotlib.pyplot as plt

URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"


def run_eda(source: str = URL) -> dict:
    df = pd.read_csv(source)

    # 1. Clean: drop 77%-empty 'deck', fill 'age' with median, drop 2 missing 'embarked' rows
    df = df.drop(columns=["deck"])
    df["age"] = df["age"].fillna(df["age"].median())
    df = df.dropna(subset = ["embarked", "embark_town"])

    # 2. Answer Business Quetions
    by_class = (df.groupby("pclass")["survived"].mean() * 100).round(1)
    by_who = (df.groupby("who")["survived"].mean() * 100).round(1)
    # 3. Save Charts
    by_class.plot(kind = "bar", color = "navy", title = "Survival Rate (%) by Ticket Class")
    plt.ylabel("Survival %")
    plt.tight_layout()
    plt.savefig("survival_by_class.png")
    plt.close()

    by_who.plot(kind = "bar", color = "coral", title = "Survival Rate (%) by Group")
    plt.ylabel("Survival %")
    plt.tight_layout()
    plt.savefig("survival_by_who.png")
    plt.close()

    return {
        "rows": int(len(df)),
        "avg_age": round(float(df["age"].mean()), 1),
        "avg_fare": round(float(df["fare"].mean()), 2),
        "class_1_survival": float(by_class[1]),
        "class_3_survival": float(by_class[3]),
    }


if __name__ == "__main__":
    print("Titanic Insights:", run_eda())
