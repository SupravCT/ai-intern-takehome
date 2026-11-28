import re
from collections import Counter
from nltk.corpus import stopwords
import nltk
import json
from nltk.stem import PorterStemmer

def clean_tickets(tickets):
    cleaned_tickets = []
    seen_ticket_ids = set()

    for ticket in tickets:
        ticket_id = ticket["ticket_id"]
        if ticket_id in seen_ticket_ids:
            continue
        seen_ticket_ids.add(ticket_id)

        query = ticket["query"]
        if query is None or query.strip() == "":
            continue

        query = re.sub(r"<[^>]*>", " ", query)
        query = " ".join(query.split())

        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets

stemmer = PorterStemmer()

try:
    STOP_WORDS = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    STOP_WORDS = set(stopwords.words("english"))

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = text.split()

    filtered_tokens = []

    for word in tokens:
        if word not in STOP_WORDS:
            filtered_tokens.append(word)

    stemmed_tokens = []

    for word in filtered_tokens:
        stemmed_word = stemmer.stem(word)
        stemmed_tokens.append(stemmed_word)
    
    return stemmed_tokens


def analyze_tickets(cleaned_tickets):
    category_counts = Counter()
    keyword_counts = Counter()

    tokenized_tickets = []

    for ticket in cleaned_tickets:

        category = ticket["category"]
        category_counts[category] += 1

        tokens = preprocess_text(ticket["query"])

        keyword_counts.update(tokens)

        tokenized_ticket = ticket.copy()
        tokenized_ticket["tokens"] = tokens

        tokenized_tickets.append(tokenized_ticket)


    print("\nTickets per category:")
    print(dict(category_counts))
    print("\nTop 5 keywords:")

    for word, count in keyword_counts.most_common(5):
        print(f"{word}: {count}")

    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as file:
        json.dump(tokenized_tickets, file, indent=4, ensure_ascii=False)

    print("\nCleaned tickets saved successfully!")

    return tokenized_tickets

if __name__ == "__main__":

    with open("data/support_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    cleaned_tickets = clean_tickets(tickets)

    print("Original tickets:", len(tickets))
    print("Cleaned tickets:", len(cleaned_tickets))

    analyze_tickets(cleaned_tickets)