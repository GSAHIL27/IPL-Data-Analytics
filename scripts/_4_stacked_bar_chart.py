"""
This script analyzes IPL match data to calculate
the number of matches played by each team in every season
and visualizes it using a stacked bar chart.
"""

import csv
import matplotlib.pyplot as plt


def calculate_matches_by_team_by_season(matches_file):
    """
    Reads the IPL matches file and calculates the number of matches
    played by each team for every season.

    Args:
        matches_file (str): Path to the matches.csv file.

    Returns:
        dict: Nested dictionary in the format {season: {team: matches_played}}.
    """
    matches_count = {}

    with open(matches_file, 'r', encoding='utf-8') as file:
        matches_reader = csv.DictReader(file)

        for match in matches_reader:
            season = match["season"]
            team1 = match["team1"].strip()
            team2 = match["team2"].strip()

            if season not in matches_count:
                matches_count[season] = {}

            matches_count[season][team1] = matches_count[season].get(team1, 0) + 1
            matches_count[season][team2] = matches_count[season].get(team2, 0) + 1

    return matches_count


def plot_stacked_matches(matches_count):
    """
    Creates and saves a stacked bar chart showing matches played
    by each IPL team per season.

    Args:
        matches_count (dict): Nested dictionary {season: {team: matches_played}}.
    """
    seasons = sorted(matches_count.keys(), key=int)

    all_teams = sorted(
        {team for season_data in matches_count.values() for team in season_data}
    )

    # Create data matrix for plotting
    team_match_data = {
        team: [matches_count[season].get(team, 0) for season in seasons]
        for team in all_teams
    }

    plt.figure(figsize=(14, 7))
    bottom_values = [0] * len(seasons)

    for team in all_teams:
        plt.bar(seasons, team_match_data[team], bottom=bottom_values, label=team)
        bottom_values = [sum(x) for x in zip(bottom_values, team_match_data[team])]

    plt.title("Number of Matches Played by Team by Season", fontsize=14, weight='bold')
    plt.xlabel("Season")
    plt.ylabel("Number of Matches")
    plt.legend(title="Team", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()

    plt.savefig("../plots/stacked_matches_by_team_by_season.png")
    plt.show()


def execute():
    """
    Main function to calculate match counts and plot the visualization.
    """
    matches_file = "../data/matches.csv"
    matches_count = calculate_matches_by_team_by_season(matches_file)

    print("Matches played by each team by season:")
    for season, teams in matches_count.items():
        print(f"\nSeason {season}:")
        for team, count in teams.items():
            print(f"  {team}: {count}")

    plot_stacked_matches(matches_count)


if __name__ == "__main__":
    execute()
