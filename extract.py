import json

from claude import MODEL, client
from contracts import TITLES, load

PROMPT = """Extract the contract's fields.
Answer with only a JSON object with the fields parties, start_date, renewal_date, notice_period_days, contract_type, contract_type_detail, monthly_fee and annual_total.

<example>
{"parties": ["Hollin Print", "Ardent Freight Ltd"], "start_date": "2025-06-01", "renewal_date": "2026-06-01", "notice_period_days": 30, "contract_type": "service", "contract_type_detail": null, "monthly_fee": 500, "annual_total": 6000}
</example>"""


def extract(contract):
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        messages=[{"role": "user", "content": f"<contract>\n{contract}\n</contract>\n\n{PROMPT}"}],
    )
    text = next(block.text for block in response.content if block.type == "text")
    return json.loads(text)


if __name__ == "__main__":
    for name in TITLES:
        print(f"\n{TITLES[name]}")
        try:
            print(json.dumps(extract(load(name)), indent=2))
        except json.JSONDecodeError as error:
            print(f"  JSONDecodeError: {error}")
