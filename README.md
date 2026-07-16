# Rule-Based AI Chatbot

A Python chatbot built with control-flow logic (no ML/NLP involved) that handles greetings, answers order-status questions from a live dataset, and logs every conversation to Google Sheets in real time.

Built as **Project 1** of the DecodeLabs AI Engineering Internship — Industrial Training Kit, Batch 2026.

## Features

- **Keyword-based response matching** — understands greetings and help requests regardless of capitalization or surrounding words (e.g. "Hello there!" and "hello" both match)
- **Stateful, multi-turn conversation** — the bot can ask a follow-up question ("What's your Order ID?") and correctly interpret the next message as the answer
- **Live data lookups** — searches a real order dataset (via `pandas`) to answer order-status questions
- **Persistent conversation logging** — every exchange (timestamp, user message, bot reply) is saved to a Google Sheet using `gspread`
- **Graceful error handling** — network or permissions issues while logging don't crash the bot; a missing dataset fails with a clear message instead of a raw traceback
- **Object-oriented design** — the entire bot is encapsulated in a single `ChatBot` class

## How it works

1. The bot loads its rule set, the order dataset, and connects to Google Sheets once, at startup.
2. Every user message goes through one of four paths:
   - **Awaiting an Order ID** → looks it up in the dataset and returns its status
   - **"bye"** → says goodbye and exits
   - **"order" / "status"** → asks for an Order ID and waits for the next message
   - **Anything else** → checked word-by-word against the rule set, with a fallback response if nothing matches
3. Every exchange is logged to Google Sheets with a timestamp, regardless of which path it took.

## Requirements

- Python 3.x
- `pandas`
- `openpyxl`
- `gspread`
- `google-auth`

Install with:

```bash
pip install pandas openpyxl gspread google-auth
```

## Setup

### 1. Dataset

Place your order dataset (`.xlsx`) somewhere on disk and update the file path inside `ChatBot.__init__`:

```python
self.df = pd.read_excel("path/to/your/dataset.xlsx")
```

Expected columns include at least `OrderID` and `OrderStatus`.

### 2. Google Sheets credentials

1. Create a Google Cloud project and enable the **Google Sheets API** and **Google Drive API**.
2. Create a **Service Account**, generate a JSON key, and save it as `credentials.json` in the project folder.
3. Create a Google Sheet (e.g. `ChatBot-Project`) and share it with the service account's email address (found in the JSON file, under `client_email`), giving it **Editor** access.
4. Update the sheet name in `ChatBot.__init__` if you used a different name:

```python
sheet = gc.open("ChatBot-Project")
```

> **Note:** `credentials.json` contains sensitive access keys. Do not commit it to a public repository.

## Running the bot

```bash
python chatbot.py
```

Type a message and press Enter. Type `bye` to exit.

## Example conversation

```
Bot: Welcome To A Rule-Based AI ChatBot!
Bot: Type 'Bye' to exit
You: Hello
Bot: Hi, How are you doing today!
You: status
Bot: What's your Order ID:
You: ORD200112
Bot: Shipped
You: bye
Bot: Goodbye!
```

## What I learned building this

- Control flow and dictionary-based rule matching as an alternative to long if/elif chains
- Managing conversational state across multiple turns
- Reading and filtering tabular data with `pandas`
- Authenticating with and writing to external APIs (Google Sheets via `gspread`)
- Defensive programming with `try`/`except` to keep a program running through external failures
- Structuring a multi-feature script as a single, organized Python class

## Project status

Core functionality complete: rule matching, stateful order lookups, Google Sheets logging, and error handling are all implemented and tested.

Possible future improvements:
- Expand the rule set / vocabulary
- Add more dataset-driven intents (e.g. sales totals, referral source stats)
- Move the file paths and sheet name into a config file instead of hardcoding them
