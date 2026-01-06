import logging
from pathlib import Path

import pandas as pd

from advent_of_code_2025.constants import ASSETS_LOCATION


class SafeCracker:
    def __init__(self):
        self.current_location: int = 50  # starts at 50 always
        self.dial_max: int = 99
        self.zero_count: int = 0

    def _move_dial(self, direction: str, steps: int) -> int:
        """
        Moves the dial for the safe, accounting for wrap-around at max.

        Args:
            direction (str): Direction to move the dial ("L" for left, "R" for right).
            steps (int): Number of steps to move the dial.

        Returns:
            int: Current location of the dial after the move.
        """
        if direction == "L":
            self.current_location = self.current_location - steps
        elif direction == "R":
            self.current_location = self.current_location + steps

        self.current_location = self.current_location % (self.dial_max + 1)

        if self.current_location == 0:
            self.zero_count += 1

        logging.info(
            f"Dial moved {direction}{steps}, current location: {self.current_location}"
        )
        return self.current_location

    def solve(self, df: pd.DataFrame) -> int:
        """
        Solve the safe cracking puzzle using the provided DataFrame. The DataFrame must
        contain a single column 'input' with the dial movements. e.g. "R10", "L406".

        Args:
            df (pd.DataFrame): DataFrame containing the dial movements.

        Returns:
            int: The number of times the dial lands on zero.
        """
        for _, row in df.iterrows():
            direction, steps = str(row["input"])[0], int(str(row["input"])[1:])
            self._move_dial(direction, steps)
        return self.zero_count


def ingest_input_file(filepath: str) -> pd.DataFrame:
    """Ingests the input CSV file and returns a pandas DataFrame.

    Args:
        filepath (str): Path to the input file.

    Returns:
        pd.DataFrame: df containing the data from the CSV file.
    """
    with open(filepath, "r") as file:
        data = file.readlines()
    data = [line.strip() for line in data]
    df = pd.DataFrame(data, columns=["input"])
    return df


def run(input_filepath: str = f"{ASSETS_LOCATION}/{Path(__file__).stem}_input.txt"):
    logging.info("Starting...")
    logging.info("Ingesting input file...")
    df = ingest_input_file(input_filepath)
    logging.info(f"Input file ingested with {len(df)} rows.")
    logging.info("First 5 rows of the input data:")
    logging.info(df.head(5))
    safe_cracker = SafeCracker()
    zero_count = safe_cracker.solve(df)
    logging.info(f"The dial landed on zero {zero_count} times.")
    return zero_count
