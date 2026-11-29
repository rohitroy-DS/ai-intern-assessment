"""Part 1: Clean helpdesk tickets and do basic NLP preprocessing.

Reads data/support_tickets.json, removes duplicates and invalid
tickets, cleans the query text, tokenizes it, and prints summary
statistics. Saves the cleaned records to data/cleaned_tickets.json.
"""

import json
import re
from collections import Counter

STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to", "from",
    "or", "can", "how", "what", "after"
}


def clean_tickets(tickets):
    """Remove duplicates and invalid tickets, strip HTML and whitespace.

    Keeps the first ticket for each ticket_id. Drops tickets whose
    query is None, empty, or only whitespace.
    """
    seen_ids = set()
    cleaned = []
    for ticket in tickets:
        ticket_id = ticket["ticket_id"]
        if ticket_id in seen_ids:
            continue
        seen_ids.add(ticket_id)

        query = ticket["query"]
        if query is None or not query.strip():
            continue

        query = re.sub(r"<[^>]+>", "", query)  # remove HTML tags like <br>
        query = query.strip()
        cleaned.append({
            "ticket_id": ticket_id,
            "category": ticket["category"],
            "query": query,
            "status": ticket["status"],
        })
    return cleaned


def preprocess_text(text):
    """Lowercase, remove punctuation, tokenize, drop stop words."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)  # keep only letters/numbers
    tokens = text.split()
    return [word for word in tokens if word not in STOP_WORDS]


def analyze_tickets(cleaned_tickets):
    """Count tickets per category, find top keywords, save cleaned data."""
    category_counts = Counter(t["category"] for t in cleaned_tickets)

    all_tokens = []
    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket["query"])
        ticket["tokens"] = tokens
        all_tokens.extend(tokens)
    top_keywords = Counter(all_tokens).most_common(5)

    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as f:
        json.dump(cleaned_tickets, f, indent=2)

    return category_counts, top_keywords


if __name__ == "__main__":
    with open("data/support_tickets.json", encoding="utf-8") as f:
        tickets = json.load(f)

    print(f"loaded {len(tickets)} tickets")
    cleaned = clean_tickets(tickets)
    print(f"valid tickets after cleaning: {len(cleaned)}")

    counts, top_keywords = analyze_tickets(cleaned)
    print("tickets per category:", dict(counts))
    print("top 5 keywords:")
    for word, count in top_keywords:
        print(f"  {word}: {count}")
    print("cleaned_tickets.json saved")