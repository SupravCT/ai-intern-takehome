import requests
import logging

API_URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def fetch_posts(url=API_URL):
    try:
        logging.info("Starting API request")

        response = requests.get(url, timeout=10)

        response.raise_for_status()

        data = response.json()

        first_five_posts = data[:5]
        documents = transform_posts(first_five_posts)

        logging.info("Successfully fetched posts")

        return documents
    
    except requests.exceptions.Timeout:
        logging.warning("Request timed out. Using fallback documents.")
        return get_fallback_documents()
    except requests.exceptions.ConnectionError:
        logging.warning("Could not connect to API")
        return get_fallback_documents()

    except requests.exceptions.HTTPError:
        logging.warning("API returned an unsuccessful HTTP status")
        return get_fallback_documents()
    

def transform_posts(posts):

    documents = []

    for post in posts:

        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        }

        documents.append(document)

    return documents


def get_fallback_documents():
    fallback_documents = [
        {
            "doc_id": 101,
            "title": "Mock Document 1",
            "content": "This is the first fallback document.",
            "word_count": 6
        },
        {
            "doc_id": 102,
            "title": "Mock Document 2",
            "content": "This is the second fallback document.",
            "word_count": 6
        }
    ]

    return fallback_documents

if __name__ == "__main__":

    documents = fetch_posts()

    print("\nNumber of documents:", len(documents))

    for document in documents:
        print("\nDocument ID:", document["doc_id"])
        print("Title:", document["title"])
        print("Content:", document["content"])
        print("Word count:", document["word_count"])