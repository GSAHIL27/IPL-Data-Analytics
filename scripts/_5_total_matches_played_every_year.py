# pylint: disable=import-error
"""
Module to calculate and plot the number of IPL matches played per year.
"""

import csv
import matplotlib.pyplot as plt

# Constants
SEASON_COLUMN = 'season'


def calculate_matches_per_year(matches_file):
    """
    Calculate the total number of IPL matches played per season.

    Args:
        matches_file (str): Path to the matches CSV file.

    Returns:
        dict[str, int]: Dictionary mapping season (year) to match count.
    """
    matches_per_year = {}

    with open(matches_file, 'r', encoding='utf-8') as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            season = match[SEASON_COLUMN]
            matches_per_year[season] = matches_per_year.get(season, 0) + 1

    return matches_per_year


def plot_matches_per_year(matches_per_year):
    """
    Plot a bar chart showing the number of IPL matches played per season.

    Args:
        matches_per_year (dict): Mapping of season to number of matches.
    """
    years = sorted(matches_per_year.keys())
    match_counts = [matches_per_year[year] for year in years]

    plt.figure(figsize=(10, 6))
    plt.bar(years, match_counts, color='skyblue')
    plt.title('Number of IPL Matches Played per Year', fontsize=14, weight='bold')
    plt.xlabel('Year')
    plt.ylabel('Number of Matches')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


def execute():
    """
    Execute the IPL matches per year analysis and visualization.
    """
    matches_file = '../data/matches.csv'
    matches_per_year = calculate_matches_per_year(matches_file)
    plot_matches_per_year(matches_per_year)


if __name__ == '__main__':
    execute()
