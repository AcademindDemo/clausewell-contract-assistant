import sys

from claude import MODEL, client
from contracts import TITLES, load

SYSTEM = """You are Clausewell's contract assistant. You answer customers' questions about their contracts.
Answer only from the contract. Don't use general knowledge about contracts.
If the contract doesn't cover the question, say so.
Saying the contract doesn't cover a question is a correct answer."""


def ask(name, question):
    document = {
        "type": "document",
        "source": {"type": "text", "media_type": "text/plain", "data": load(name)},
        "title": TITLES[name],
        "context": "Signed copy, uploaded by the customer",
        "citations": {"enabled": True},
    }
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=SYSTEM,
        messages=[{"role": "user", "content": [document, {"type": "text", "text": question}]}],
    )
    return response.content


def show(content):
    sources = []
    for block in content:
        if block.type != "text":
            continue
        print(block.text, end="")
        for citation in block.citations or []:
            sources.append(citation)
            print(f"[{len(sources)}]", end="")
    print("\n")
    for number, citation in enumerate(sources, 1):
        print(f"[{number}] {citation.document_title}: {citation.cited_text.strip()}")


if __name__ == "__main__":
    name, question = sys.argv[1:]
    show(ask(name, question))
