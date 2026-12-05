import sys

from claude import MODEL, client
from contracts import TITLES, load
from search import search, search_result

SYSTEM = """You are Clausewell's contract assistant. You answer customers' questions about their contracts.
Answer only from the contract. Don't use general knowledge about contracts.
If the contract doesn't cover the question, say so.
Saying the contract doesn't cover a question is a correct answer."""


def answer(content):
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=SYSTEM,
        messages=[{"role": "user", "content": content}],
    )
    return response.content


def ask(name, question):
    document = {
        "type": "document",
        "source": {"type": "text", "media_type": "text/plain", "data": load(name)},
        "title": TITLES[name],
        "context": "Signed copy, uploaded by the customer",
        "citations": {"enabled": True},
    }
    return answer([document, {"type": "text", "text": question}])


def ask_all(question):
    results = [search_result(chunk) for chunk in search(question)]
    return answer([*results, {"type": "text", "text": question}])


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
        title = citation.title if citation.type == "search_result_location" else citation.document_title
        print(f"[{number}] {title}: {citation.cited_text.strip()}")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        show(ask(*sys.argv[1:]))
    else:
        show(ask_all(sys.argv[1]))
