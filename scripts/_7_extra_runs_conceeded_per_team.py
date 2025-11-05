"""
Script to analyze extra runs conceded by each IPL team in the 2016 season.
Reads match and delivery data from CSV files and visualizes results in a bar chart.
"""

import csv
import matplotlib.pyplot as plt

# Constants for column names
MATCH_ID_COLUMN = 'id'
SEASON_COLUMN = 'season'
BOWLING_TEAM_COLUMN = 'bowling_team'
EXTRA_RUNS_COLUMN = 'extra_runs'
MATCH_ID_DELIVERIES_COLUMN = 'match_id'


def get_match_ids_for_2016(matches_file):
    """
    Retrieve all match IDs for the 2016 IPL season.

    Args:
        matches_file (str): Path to the matches CSV file.

    Returns:
        set: Set of match IDs (as strings) corresponding to 2016 season.
    """
    match_ids_2016 = set()

    with open(matches_file, 'r', encoding='utf-8') as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            if match.get(SEASON_COLUMN) == '2016':
                match_ids_2016.add(match.get(MATCH_ID_COLUMN))

    return match_ids_2016


def calculate_extra_runs_2016(deliveries_file, match_ids_2016):
    """
    Calculate extra runs conceded by each team in the 2016 IPL season.

    Args:
        deliveries_file (str): Path to the deliveries CSV file.
        match_ids_2016 (set): Set of match IDs for the 2016 season.

    Returns:
        dict: Dictionary mapping bowling team names to total extra runs.
    """
    extra_runs_by_team = {}

    with open(deliveries_file, 'r', encoding='utf-8') as file:
        deliveries_reader = csv.DictReader(file)
        for delivery in deliveries_reader:
            if delivery.get(MATCH_ID_DELIVERIES_COLUMN) in match_ids_2016:
                bowling_team = delivery.get(BOWLING_TEAM_COLUMN)
                extra_runs = int(delivery.get(EXTRA_RUNS_COLUMN, 0))

                extra_runs_by_team[bowling_team] = (
                    extra_runs_by_team.get(bowling_team, 0) + extra_runs
                )

    return extra_runs_by_team


def plot_extra_runs_2016(extra_runs_by_team):
    """
    Plot a bar chart showing extra runs conceded per team in IPL 2016.

    Args:
        extra_runs_by_team (dict): Mapping of team name to total extra runs.
    """
    teams = list(extra_runs_by_team.keys())
    extra_runs = list(extra_runs_by_team.values())

    plt.figure(figsize=(10, 6))
    plt.bar(teams, extra_runs, color='coral', edgecolor='black')

    plt.title('Extra Runs Conceded per Team in IPL 2016', fontsize=14, weight='bold')
    plt.xlabel('Teams', fontsize=12)
    plt.ylabel('Extra Runs Conceded', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


def execute():
    """Main execution function to run the analysis."""
    matches_file = '../data/matches.csv'      # Adjust path if needed
    deliveries_file = '../data/deliveries.csv'

    match_ids_2016 = get_match_ids_for_2016(matches_file)
    extra_runs_by_team = calculate_extra_runs_2016(deliveries_file, match_ids_2016)

    print("Extra runs conceded per team in IPL 2016:")
    for team, runs in extra_runs_by_team.items():
        print(f"{team}: {runs}")

    plot_extra_runs_2016(extra_runs_by_team)


if __name__ == '__main__':
    execute()
