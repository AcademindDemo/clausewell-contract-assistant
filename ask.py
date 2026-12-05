import sys

from claude import MODEL, client
from contracts import load

SYSTEM = "You are Clausewell's contract assistant. You answer customers' questions about their contracts."


def ask(name, question):
    contract = f"<document>\n<source>{name}.txt</source>\n<document_content>\n{load(name)}\n</document_content>\n</document>"
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=SYSTEM,
        messages=[{"role": "user", "content": f"{contract}\n\n{question}"}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


if __name__ == "__main__":
    name, question = sys.argv[1:]
    print(ask(name, question))
