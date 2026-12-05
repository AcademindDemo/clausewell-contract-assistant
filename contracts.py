from pathlib import Path

FOLDER = Path(__file__).parent / "contracts"

TITLES = {
    "pellbrook-ardent": "Pellbrook–Ardent Services Agreement",
    "marrowby-ardent": "Marrowby–Ardent Services Agreement",
    "brightwell-ardent": "Brightwell–Ardent Cleaning Services Agreement",
    "quayline-ardent": "Quayline–Ardent Commercial Lease",
}


def load(name):
    return (FOLDER / f"{name}.txt").read_text()
