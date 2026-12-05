import json
from pathlib import Path

RECORDS = Path(__file__).parent / "records.jsonl"
REVIEW_QUEUE = Path(__file__).parent / "review_queue.jsonl"


def append(path, entry):
    with path.open("a") as file:
        file.write(json.dumps(entry) + "\n")


def save(name, record):
    record["contract_type"] = record["contract_type"].lower()
    append(RECORDS, {"contract": name, **record})


def review(name, record, problems):
    append(REVIEW_QUEUE, {"contract": name, "record": record, "problems": problems})
