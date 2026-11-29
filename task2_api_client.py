"""Part 2: Fetch sample posts from a public API with error handling.

Sends a GET request to jsonplaceholder.typicode.com/posts, takes the
first 5 posts, and reshapes each one into a clean document dict.
If the request fails, logs a warning and returns 2 mock documents
so the program keeps working offline.
"""

import logging
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def fetch_posts(url=API_URL, limit=5):
    """Fetch posts from the API and return the first `limit` as documents."""
    logging.info("Request started: GET %s", url)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        posts = response.json()
        logging.info("Request succeeded: received %d posts", len(posts))
    except requests.exceptions.Timeout:
        logging.warning("Request timed out after 10 seconds, using fallback data")
        return fallback_documents()
    except requests.exceptions.ConnectionError:
        logging.warning("Connection failed, using fallback data")
        return fallback_documents()
    except requests.exceptions.HTTPError as exc:
        logging.warning("HTTP error %s, using fallback data", exc)
        return fallback_documents()

    documents = []
    for post in posts[:limit]:
        documents.append({
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split()),
        })
    return documents


def fallback_documents():
    """Return 2 mock documents when the API is unreachable."""
    docs = [
        {"doc_id": 1, "title": "Fallback post one",
         "content": "This is mock data used when the API is unavailable."},
        {"doc_id": 2, "title": "Fallback post two",
         "content": "The program continues with local data instead of crashing."},
    ]
    for doc in docs:
        doc["word_count"] = len(doc["content"].split())
    return docs


if __name__ == "__main__":
    docs = fetch_posts()
    print(f"fetched {len(docs)} documents")
    for doc in docs:
        print(doc)