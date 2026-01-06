import argparse
import importlib
import logging
from dataclasses import dataclass

from advent_of_code_2025.constants import DAYS as DAYS


@dataclass
class Config:
    day: int
    part: int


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
    parser.add_argument(
        "--part",
        type=int,
        default=1,
        help="Part of the day's puzzle to solve (1 or 2). Default is 1.",
    )
    args = parser.parse_args()
    config = Config(day=args.day, part=args.part)
    if config.day not in DAYS:
        raise ValueError(f"Day {config.day} is not started yet.")
    return config


def app(part: int = 1):
    config = setup()
    logging.info(f"Running solution for AOC Day {config.day}...")
    module_name = f"advent_of_code_2025.day_{config.day}"
    module = importlib.import_module(module_name)
    module.run(part=config.part)


if __name__ == "__main__":
    app()
