"""
Module to calculate and plot total runs scored by each IPL team.

Reads 'deliveries.csv' and produces a bar chart showing total runs
scored by all teams in IPL history. Saves the plot to:
'../plots/total_runs_by_team.png'
"""

import csv
import matplotlib.pyplot as plt

# File paths (relative)
DELIVERIES_FILE = '../data/deliveries.csv'
OUTPUT_FILE = '../plots/total_runs_by_team.png'


def calculate_total_runs(deliveries_file):
    """
    Calculate total runs scored by each team across all IPL matches.
    """
    total_runs_by_team = {}

    with open(deliveries_file, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            team = row['batting_team']
            runs = int(row['total_runs'])
            total_runs_by_team[team] = total_runs_by_team.get(team, 0) + runs

    return total_runs_by_team


def plot_total_runs(total_runs_by_team):
    """
    Plot a bar chart showing total runs scored by each team.
    """
    plt.figure(figsize=(10, 6))
    plt.bar(total_runs_by_team.keys(), total_runs_by_team.values(), color='skyblue')
    plt.title('Total Runs Scored by Each Team in IPL History', fontsize=14, weight='bold')
    plt.xlabel('Teams', fontsize=12)
    plt.ylabel('Total Runs', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.show()

    print(f"\n Plot saved successfully at: {OUTPUT_FILE}")


def print_total_runs(total_runs_by_team):
    """
    Print the total runs scored by each team to the console.
    """
    print("Total Runs by Team:\n")
    for team, runs in total_runs_by_team.items():
        print(f"{team}: {runs}")


def execute():
    """
    Main function.
    """
    total_runs = calculate_total_runs(DELIVERIES_FILE)
    print_total_runs(total_runs)
    plot_total_runs(total_runs)


if __name__ == '__main__':
    execute()
