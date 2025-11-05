# pylint: disable=import-error
"""
Module to calculate and plot the top 10 RCB batsmen by total runs in IPL.
"""
import csv
import matplotlib.pyplot as plt


# Constant for filtering team
RCB_TEAM_NAME = "Royal Challengers Bangalore"


def calculate_top_batsmen_rcb(deliveries_file):
    """
    Calculates total runs scored by each batsman for RCB.
    Reads the CSV file line by line for memory efficiency.
    """
    batsman_runs = {}

    # Directly open the file assuming script is in `scripts/` and data is in `../data/`
    with open(f"../data/{deliveries_file}", "r", encoding="utf-8") as f:
        deliveries_reader = csv.DictReader(f)
        for delivery in deliveries_reader:
            if delivery["batting_team"] != RCB_TEAM_NAME:
                continue

            batsman = delivery["batsman"]
            runs = int(delivery["batsman_runs"])
            batsman_runs[batsman] = batsman_runs.get(batsman, 0) + runs

    # Sort descending by runs and get top 10
    top_batsmen = sorted(batsman_runs.items(), key=lambda x: x[1], reverse=True)[:10]
    return top_batsmen


def plot_top_batsmen_rcb(top_batsmen):
    """
    Plots a bar chart of top 10 batsmen by total runs for RCB.
    """
    batsmen = [b[0] for b in top_batsmen]
    runs = [b[1] for b in top_batsmen]

    plt.figure(figsize=(10, 6))
    plt.bar(batsmen, runs, color="crimson")
    plt.title("Top 10 RCB Batsmen by Total Runs", fontsize=14, weight="bold")
    plt.xlabel("Batsman")
    plt.ylabel("Total Runs")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    # Save plot directly (no os.makedirs)
    plt.savefig("../plots/top_10_batsmen_rcb.png")
    plt.show()


def execute():
    """
    Executes the overall process — calculate and plot.
    """
    deliveries_file = "deliveries.csv"
    top_batsmen = calculate_top_batsmen_rcb(deliveries_file)

    print("Top 10 RCB Batsmen by Total Runs:\n")
    for batsman, runs in top_batsmen:
        print(f"{batsman}: {runs}")

    plot_top_batsmen_rcb(top_batsmen)


if __name__ == "__main__":
    execute()
