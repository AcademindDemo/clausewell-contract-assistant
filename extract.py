import json

from claude import MODEL, client
from contracts import TITLES, load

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
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        messages=[{"role": "user", "content": f"<contract>\n{contract}\n</contract>\n\n{PROMPT}"}],
        output_config={"format": FORMAT},
    )
    text = next(block.text for block in response.content if block.type == "text")
    return json.loads(text)


if __name__ == "__main__":
    for name in TITLES:
        print(f"\n{TITLES[name]}")
        print(json.dumps(extract(load(name)), indent=2))
