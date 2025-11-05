import csv
import os

def read_csv(filename):
    """
    Reads a CSV file from ../data/ and returns header and list of rows.
    Each row is a dictionary for easier access.
    """
    base_path = os.path.join(os.path.dirname(__file__), '..', 'data')
    file_path = os.path.join(base_path, filename)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = [row for row in reader]
        header = reader.fieldnames

    return header, data
