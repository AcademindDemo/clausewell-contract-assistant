import re

from contracts import TITLES, load


def chunks():
    for name, title in TITLES.items():
        short = title.split()[0]
        for clause in re.split(r"\n\n(?=\d+ )", load(name)):
            heading, _, text = clause.partition("\n")
            number, _, words = heading.partition(" ")
            if number.isdigit():
                yield {"source": f"contracts/{name}#{number}", "title": f"{short} §{number} {words}", "text": text}


def search(question, limit=3):
    words = {word for word in re.findall(r"[a-z]+", question.lower()) if len(word) > 3}

    def score(chunk):
        found = f"{chunk['title']} {chunk['text']}".lower()
        return sum(word in found for word in words)

    return sorted(chunks(), key=score, reverse=True)[:limit]


def search_result(chunk):
    return {
        "type": "search_result",
        "source": chunk["source"],
        "title": chunk["title"],
        "content": [{"type": "text", "text": line} for line in chunk["text"].splitlines()],
        "citations": {"enabled": True},
    }
