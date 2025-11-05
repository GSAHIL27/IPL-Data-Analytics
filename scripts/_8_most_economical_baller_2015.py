"""
Analyze IPL 2015 data to find the top 10 most economical bowlers.
Reads from matches.csv and deliveries.csv and plots a bar chart of the results.
"""

import csv
import matplotlib.pyplot as plt

# Constants for column names
MATCH_ID_COLUMN = 'id'
SEASON_COLUMN = 'season'
BOWLER_COLUMN = 'bowler'
TOTAL_RUNS_COLUMN = 'total_runs'
BALL_COLUMN = 'ball'
MATCH_ID_DELIVERIES_COLUMN = 'match_id'


def get_match_ids_for_2015(matches_file):
    """
    Retrieve all match IDs for the 2015 IPL season.

    Args:
        matches_file (str): Path to the matches CSV file.

    Returns:
        set: Set of match IDs for the 2015 season.
    """
    match_ids_2015 = set()

    with open(matches_file, 'r', encoding='utf-8') as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            if match.get(SEASON_COLUMN) == '2015':
                match_ids_2015.add(match.get(MATCH_ID_COLUMN))

    return match_ids_2015


def calculate_economy_2015(deliveries_file, match_ids_2015):
    """
    Calculate economy rate (runs per over) for all bowlers in IPL 2015.

    Args:
        deliveries_file (str): Path to the deliveries CSV file.
        match_ids_2015 (set): Set of match IDs for the 2015 season.

    Returns:
        dict: Dictionary of top 10 bowlers with the best (lowest) economy rates.
    """
    runs_by_bowler = {}
    balls_by_bowler = {}

    with open(deliveries_file, 'r', encoding='utf-8') as file:
        deliveries_reader = csv.DictReader(file)
        for delivery in deliveries_reader:
            if delivery.get(MATCH_ID_DELIVERIES_COLUMN) in match_ids_2015:
                bowler = delivery.get(BOWLER_COLUMN)
                total_runs = int(delivery.get(TOTAL_RUNS_COLUMN, 0))

                runs_by_bowler[bowler] = runs_by_bowler.get(bowler, 0) + total_runs
                balls_by_bowler[bowler] = balls_by_bowler.get(bowler, 0) + 1

    # Calculate economy rate (runs per over)
    economy_by_bowler = {}
    for bowler, runs in runs_by_bowler.items():
        overs = balls_by_bowler[bowler] / 6
        if overs > 0:
            economy = runs / overs
            economy_by_bowler[bowler] = round(economy, 2)

    # Get top 10 economical bowlers
    top_10_bowlers = dict(sorted(economy_by_bowler.items(), key=lambda x: x[1])[:10])

    return top_10_bowlers


def plot_top_10_economical_bowlers(top_10_bowlers):
    """
    Plot a bar chart of the top 10 economical bowlers in IPL 2015.

    Args:
        top_10_bowlers (dict): Bowler names mapped to their economy rates.
    """
    bowlers = list(top_10_bowlers.keys())
    economy_rates = list(top_10_bowlers.values())

    plt.figure(figsize=(10, 6))
    plt.bar(bowlers, economy_rates, color='mediumseagreen', edgecolor='black')

    plt.title('Top 10 Economical Bowlers in IPL 2015', fontsize=14, weight='bold')
    plt.xlabel('Bowler', fontsize=12)
    plt.ylabel('Economy Rate', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


def execute():
    """Main function to run IPL 2015 economy analysis."""
    matches_file = '../data/matches.csv'
    deliveries_file = '../data/deliveries.csv'

    match_ids_2015 = get_match_ids_for_2015(matches_file)
    top_10_bowlers = calculate_economy_2015(deliveries_file, match_ids_2015)

    print("Top 10 Economical Bowlers in IPL 2015:")
    for bowler, economy in top_10_bowlers.items():
        print(f"{bowler}: {economy}")

    plot_top_10_economical_bowlers(top_10_bowlers)


if __name__ == '__main__':
    execute()
