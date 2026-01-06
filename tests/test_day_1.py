from advent_of_code_2025.day_1 import run as day_1_run

TEST_FILEPATH = "assets/day_1_example.txt"


def test_day_1_run():
    password = day_1_run(input_filepath=TEST_FILEPATH)
    assert password == 3


def test_day_1_part_two_run():
    password = day_1_run(input_filepath=TEST_FILEPATH, part=2)
    assert password == 6
