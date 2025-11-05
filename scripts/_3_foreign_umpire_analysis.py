# pylint: disable=import-error
"""
Module to calculate and plot the number of foreign umpires by country in IPL.

This script reads umpire-country data from '../data/umpire_countries.csv',
counts the number of foreign umpires in IPL matches (from 'matches.csv'),
and plots a bar chart showing the distribution.
"""

import csv
import matplotlib.pyplot as plt


def load_umpire_countries(file_path="../data/umpire_countries.csv"):
    """
    Loads umpire-country mapping from a CSV file.

    Args:
        file_path (str): Path to the CSV file containing 'Umpire' and 'Country' columns.

    Returns:
        dict[str, str]: Dictionary mapping umpire names to their country.
    """
    umpire_countries = {}
    try:
        with open(file_path, "r", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                umpire = row.get("Umpire")
                country = row.get("Country")
                if umpire and country:
                    umpire_countries[umpire.strip()] = country.strip()
    except FileNotFoundError:
        print(f"❌ Error: Could not find umpire country file at {file_path}")
    return umpire_countries


def calculate_foreign_umpires(matches_file, umpire_countries):
    """
    Counts the number of foreign umpires (non-Indian) by country in IPL matches.

    Args:
        matches_file (str): The name of the matches CSV file.
        umpire_countries (dict): Mapping of umpire names to their countries.

    Returns:
        dict[str, int]: Dictionary mapping country → number of appearances.
    """
    umpire_country_count = {}

    with open(f"../data/{matches_file}", "r", encoding="utf-8") as f:
        matches_reader = csv.DictReader(f)
        for match in matches_reader:
            for umpire_field in ["umpire1", "umpire2", "umpire3"]:
                umpire_name = match.get(umpire_field)
                if not umpire_name:
                    continue

                country = umpire_countries.get(umpire_name)
                if country and country.lower() != "india":
                    umpire_country_count[country] = umpire_country_count.get(country, 0) + 1

    return umpire_country_count


def plot_foreign_umpires(umpire_country_count):
    """
    Plots the number of foreign umpires by country and saves it as a PNG.
    """
    countries = list(umpire_country_count.keys())
    counts = list(umpire_country_count.values())

    plt.figure(figsize=(8, 6))
    plt.bar(countries, counts, color="teal")
    plt.title("Number of Foreign Umpires by Country in IPL", fontsize=14, weight="bold")
    plt.xlabel("Country")
    plt.ylabel("Number of Umpires")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("../plots/foreign_umpire_analysis.png")
    plt.show()


def execute():
    """
    Executes the analysis and visualization of foreign umpires.
    """
    matches_file = "matches.csv"
    umpire_countries = load_umpire_countries()

    if not umpire_countries:
        print("❌ No umpire country data loaded. Please check the CSV file.")
        return

    umpire_country_count = calculate_foreign_umpires(matches_file, umpire_countries)

    print("\nForeign Umpires by Country in IPL:\n")
    for country, count in umpire_country_count.items():
        print(f"{country}: {count}")

    plot_foreign_umpires(umpire_country_count)


if __name__ == "__main__":
    execute()
