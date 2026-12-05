# Clausewell contract assistant

Clausewell (clausewellhq.com) helps companies keep track of their contracts. This assistant does two jobs:

- **Extract** a contract's fields (parties, dates, notice period, type, fees) so they can be saved to a contracts table.
- **Answer** a customer's questions about one of their contracts, or search all contracts' clauses for the answer.

The contracts in `contracts/` are made up: Ardent Freight Ltd and its customers and suppliers.

This is a demo for Academind's Claude Certified Developer course. It's written in Python, but the concepts are the same in any language Anthropic's SDKs serve.

## Run it

You need [uv](https://docs.astral.sh/uv/) and your own Claude API key in `ANTHROPIC_API_KEY`.

```sh
export ANTHROPIC_API_KEY=...
uv run extract.py
uv run ask.py pellbrook-ardent "Can we cancel before it renews?"
uv run ask.py "When does the Pellbrook contract renew, and how much notice do we need to cancel?"
```

Each step of the course's build is a tag: `git checkout step-1-before`, and so on.
