# AI Intern — Pre-Hiring Take-Home Assignment

## Project Overview

This repository contains my submission for the AI Intern Pre-Hiring Take-Home Assignment.

The project covers Python data cleaning, basic Natural Language Processing (NLP), public API integration, error handling, and fundamental concepts related to Prompt Engineering, Retrieval-Augmented Generation (RAG), and AI Safety.

## Project Structure

```text
AI_Intern_assignment/
│
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Environment Setup

Requires Python 3.x. Run all commands from the project root folder, because the scripts use relative paths such as `data/support_tickets.json`.

### 1. Clone the repository

```bash
git clone https://github.com/SupravCT/ai-intern-takehome.git
cd ai-intern-takehome
```

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows CMD:

```bat
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download NLTK stopwords

The NLTK English stopwords dataset is required for text preprocessing.

```bash
python -m nltk.downloader stopwords
```

The script also downloads the stopwords automatically on the first run if they are missing.

## Part 1: Python Data Cleaning & Basic NLP

**File:** `task1_nlp_cleaner.py`

This script processes the helpdesk support ticket dataset stored in `data/support_tickets.json`.

### Main functionalities

- Removes duplicate tickets based on `ticket_id`, keeping the first occurrence.
- Filters out records with null, empty, or whitespace-only queries.
- Removes HTML tags and unnecessary whitespace.
- Converts text to lowercase.
- Removes punctuation and special characters.
- Tokenizes text into individual words.
- Removes common English stopwords using NLTK.
- Applies stemming using NLTK's `PorterStemmer`.
- Counts valid tickets by category.
- Calculates the five most frequent keywords.
- Saves the cleaned and tokenized records to `data/cleaned_tickets.json`.

### Run Part 1

```bash
python task1_nlp_cleaner.py
```

### Expected output

- Original tickets: 9
- Cleaned tickets: 6
- Tickets per category: `{'IT': 3, 'HR': 2, 'Finance': 1}`

## Part 2: Public API Integration & Error Handling

**File:** `task2_api_client.py`

This script retrieves sample posts from the JSONPlaceholder public REST API.

**API Endpoint:** `https://jsonplaceholder.typicode.com/posts`

### Main functionalities

- Sends GET requests using the `requests` library.
- Uses a 10-second request timeout.
- Retrieves and extracts the first five posts.
- Transforms API responses into a structured document format containing:
  - `doc_id`
  - `title`
  - `content`
  - `word_count`
- Handles timeout, connection, and HTTP errors using `try/except`.
- Uses Python's `logging` module to record request activity.
- Returns two mock documents as fallback data when the API request fails.

### Run Part 2

```bash
python task2_api_client.py
```

An active internet connection is required to retrieve real API data. If the request fails due to a handled error, the script returns fallback documents.

To test the fallback, call `fetch_posts()` with an invalid URL or run the script with the internet disconnected.

## Part 3: Prompt Engineering, RAG & AI Safety

**File:** `ANSWERS.md`

This file contains the written answers for the three theoretical scenarios:

- **Scenario A:** System prompts, user prompt templates, hallucination control, temperature, and top_p.
- **Scenario B:** Document chunking, embeddings, and chunk overlap in RAG systems.
- **Scenario C:** Direct prompt injection and practical AI safety guardrails.

## Assumptions

- The provided support ticket JSON dataset is used as the input for Part 1.
- Duplicate tickets are identified using `ticket_id`, and the first occurrence is retained.
- Tickets with missing or whitespace-only queries are considered invalid.
- English stopwords are obtained from NLTK.
- The first five posts returned by JSONPlaceholder are used for Part 2.
- Word counts are calculated by splitting the post body using whitespace.
- Two predefined mock documents are used when the API request fails.

## Challenges Encountered

- Handling duplicate records and invalid text entries during data cleaning.
- Removing HTML tags and unnecessary whitespace while preserving readable text.
- Understanding and implementing tokenization, stopword removal, and stemming.
- Downloading the NLTK stopwords dataset separately from installing the library.
- Transforming API responses into the required dictionary structure.
- Handling API failures gracefully using exception handling and fallback data.