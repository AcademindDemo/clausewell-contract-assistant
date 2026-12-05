import json

from checks import validate
from claude import MODEL, client
from contracts import TITLES, load
from store import review, save

MAX_RETRIES = 1

PROMPT = "Extract the contract's fields."

FORMAT = {
    "type": "json_schema",
    "schema": {
        "type": "object",
        "properties": {
            "parties": {"type": "array", "items": {"type": "string"}},
            "start_date": {"type": ["string", "null"]},
            "renewal_date": {
                "type": ["string", "null"],
                "description": "The renewal date as stated in the contract's term or renewal clause; null if there is none.",
            },
            "notice_period_days": {"type": ["integer", "null"]},
            "contract_type": {"type": "string", "enum": ["service", "license", "nda", "other"]},
            "contract_type_detail": {"type": ["string", "null"]},
            "monthly_fee": {"type": ["number", "null"]},
            "annual_total": {"type": ["number", "null"]},
        },
        "required": [
            "parties",
            "start_date",
            "renewal_date",
            "notice_period_days",
            "contract_type",
            "contract_type_detail",
            "monthly_fee",
            "annual_total",
        ],
        "additionalProperties": False,
    },
}


def extract(contract):
    messages = [{"role": "user", "content": f"<contract>\n{contract}\n</contract>\n\n{PROMPT}"}]
    for attempt in range(MAX_RETRIES + 1):
        response = client.messages.create(
            model=MODEL,
            max_tokens=2048,
            messages=messages,
            output_config={"format": FORMAT},
        )
        if response.stop_reason != "end_turn":
            return None, [f"stop_reason {response.stop_reason}"]
        text = next(block.text for block in response.content if block.type == "text")
        record = json.loads(text)
        problems = validate(record)
        if not problems or attempt == MAX_RETRIES:
            return record, problems
        print(f"  Retry: {' '.join(problems)}")
        messages += [
            {"role": "assistant", "content": text},
            {"role": "user", "content": " ".join(problems)},
        ]


if __name__ == "__main__":
    for name in TITLES:
        print(f"\n{TITLES[name]}")
        record, problems = extract(load(name))
        if problems:
            review(name, record, problems)
            print(f"  Review queue: {' '.join(problems)}")
        else:
            save(name, record)
            print(f"  Saved: {json.dumps(record)}")
