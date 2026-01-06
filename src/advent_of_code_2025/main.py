import argparse
import importlib
import logging
from dataclasses import dataclass

from advent_of_code_2025.constants import DAYS as DAYS


@dataclass
class Config:
    day: int


def setup():
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--day",
        type=int,
        required=True,
        help="Advent of code day, from 1 to 24",
    )
    args = parser.parse_args()
    config = Config(day=args.day)
    if config.day not in DAYS:
        raise ValueError(f"Day {config.day} is not started yet.")
    return config


def app():
    config = setup()
    logging.info(f"Running solution for AOC Day {config.day}...")
    module_name = f"advent_of_code_2025.day_{config.day}"
    module = importlib.import_module(module_name)
    module.run()


if __name__ == "__main__":
    app()
