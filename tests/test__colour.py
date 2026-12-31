from colourlib import colourlib


def test__main__happy_path():
    assert colourlib.colour("oh hi", colourlib.RED) == "\x1b[0;31moh hi\x1b[0m"
