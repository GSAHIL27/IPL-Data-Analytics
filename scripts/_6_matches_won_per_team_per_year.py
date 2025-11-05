"""
Script to analyze and visualize the number of IPL matches won per team per year.
Generates a stacked bar chart using matplotlib.
"""

import csv
import matplotlib.pyplot as plt

# Constants for CSV column names
SEASON_COLUMN = 'season'
WINNER_COLUMN = 'winner'


def calculate_matches_won_per_team_per_year(matches_file):
    """
    Calculate the number of matches won by each team per season.

    Args:
        matches_file (str): Path to the matches CSV file.

    Returns:
        dict: Nested dictionary of the form:
              {season: {team: wins_count}}
    """
    matches_won = {}

    with open(matches_file, 'r', encoding='utf-8') as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            season = match.get(SEASON_COLUMN)
            winner = match.get(WINNER_COLUMN)

            if not winner:
                continue  # skip if no result

            matches_won.setdefault(season, {})
            matches_won[season][winner] = matches_won[season].get(winner, 0) + 1

    return matches_won


def plot_matches_won_per_team_per_year(matches_won):
    """
    Plot a stacked bar chart showing matches won per team per year.

    Args:
        matches_won (dict): Nested dictionary with season as keys and
                            team-win counts as values.
    """
    seasons = sorted(matches_won.keys())
    teams = sorted({team for data in matches_won.values() for team in data})

    # Prepare data for stacked chart
    team_wins = {team: [matches_won[season].get(team, 0) for season in seasons]
                 for team in teams}

    plt.figure(figsize=(12, 7))
    bottom = [0] * len(seasons)

    for team in teams:
        plt.bar(seasons, team_wins[team], bottom=bottom, label=team)
        bottom = [b + w for b, w in zip(bottom, team_wins[team])]

    plt.title('Number of Matches Won per Team per Year (IPL)')
    plt.xlabel('Season')
    plt.ylabel('Matches Won')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize='small')
    plt.tight_layout()
    plt.show()


def execute():
    """Main function to execute the IPL match analysis."""
    matches_file = '../data/matches.csv'  # Adjust path if needed
    matches_won = calculate_matches_won_per_team_per_year(matches_file)
    plot_matches_won_per_team_per_year(matches_won)


if __name__ == '__main__':
    execute()
