import pytest

from colourlib import colourlib


@pytest.mark.parametrize(
    "text, colour, expected",
    [
        ("empty", "", f"empty{colourlib.RESET}"),
        ("red", colourlib.RED, f"{colourlib.RED}red{colourlib.RESET}"),
        (
            "blue + bold",
            colourlib.BLUE + colourlib.BOLD,
            f"{colourlib.BLUE + colourlib.BOLD}blue + bold{colourlib.RESET}",
        ),
    ],
)
def test__colour(text: str, colour: str, expected: str):
    assert expected == colourlib.colour(text, colour)
