# 🤖 PyBot — Rule-Based Chatbot
### CodSoft AI/ML Internship | Task 1

---

## 📌 Project Overview

**PyBot** is a simple rule-based command-line chatbot built using pure Python.  
It responds to common user inputs using `if-else` logic, loops, and functions —  
no machine learning, no APIs, no external libraries required.

---

## 🗂️ Project Structure

```
codsoft_chatbot/
├── chatbot.py       ← Main Python source file
└── README.md        ← Project documentation (this file)
```

---

## ✅ Features

| Feature | Details |
|---|---|
| Greetings | Responds to hello, hi, hey |
| Well-being | Handles "how are you?" |
| Identity | Tells the user its name |
| AI Definition | Explains what Artificial Intelligence is |
| Live Date | Shows today's date using `datetime` |
| Live Time | Shows the current time using `datetime` |
| Help Menu | Lists all supported commands |
| Unknown Input | Politely handles unrecognised messages |
| Graceful Exit | Ends cleanly on `bye` / `exit` / Ctrl+C |

---

## ▶️ How to Run

Make sure you have **Python 3.6+** installed.

```bash
# Navigate to the project folder
cd codsoft_chatbot

# Run the chatbot
python chatbot.py
```

No installation needed — uses only Python's standard library.

---

## 💬 Supported Commands

```
hello / hi          →  Greeting
how are you         →  Well-being response
what is your name   →  Bot introduces itself
what is ai          →  Definition of Artificial Intelligence
what is the date    →  Today's date
what is the time    →  Current time
help                →  Show all commands
bye / exit          →  End the conversation
```

---

## 🖥️ Sample Terminal Output

```
====================================================
        Welcome to PyBot — AI Intern Project
          CodSoft Internship  |  Task 1
====================================================
  Type 'help' to see available commands.
  Type 'bye' to exit.

You: hello
PyBot: Hello! 👋 Nice to meet you. How can I help you today?

You: what is your name
PyBot: My name is PyBot 🤖 — your friendly Python-powered assistant!

You: what is ai
PyBot: Artificial Intelligence (AI) is the simulation of human intelligence
in machines that are programmed to think, learn, and solve problems.
Examples include voice assistants, recommendation systems, and chatbots!

You: what is the date
PyBot: Today's date is: Saturday, June 27, 2026 📅

You: what is the time
PyBot: The current time is: 10:35 AM ⏰

You: how are you
PyBot: I'm doing great, thanks for asking! I'm always ready to chat. 😊

You: what is python
PyBot: Sorry, I don't understand that. 🤔 Type 'help' to see what I can do!

You: help
PyBot:
╔══════════════════════════════════════════════╗
║            PyBot — Available Commands        ║
╠══════════════════════════════════════════════╣
║  hello / hi       →  Get a greeting          ║
║  how are you      →  Ask how I'm doing       ║
║  what is your name→  Learn my name           ║
║  what is ai       →  Learn about AI          ║
║  what is the date →  Get today's date        ║
║  what is the time →  Get the current time    ║
║  help             →  Show this menu          ║
║  bye / exit       →  End the conversation    ║
╚══════════════════════════════════════════════╝

You: bye
PyBot: Goodbye! 👋 It was great chatting with you!
```

---

## 🧠 Code Explanation

| Section | Purpose |
|---|---|
| `greet()` | Returns a greeting string |
| `how_are_you()` | Returns the bot's status |
| `bot_name()` | Returns the bot's name |
| `what_is_ai()` | Returns an AI definition |
| `get_date()` | Uses `datetime.date.today()` for live date |
| `get_time()` | Uses `datetime.datetime.now()` for live time |
| `show_help()` | Renders the help menu table |
| `unknown_input()` | Fallback for unrecognised input |
| `normalise(text)` | Strips + lowercases user input |
| `get_response(input)` | Routes input to the correct function |
| `main()` | Runs the loop; handles exit + empty input |

---

## 🚀 Future Improvements

- Add more Q&A topics (weather, math, jokes)
- Load responses from a JSON file for easy editing
- Add sentiment detection (positive / negative tone)
- Support multi-word synonym matching
- Add a conversation history log saved to a `.txt` file
- Build a simple GUI version using `tkinter`
- Integrate with an NLP library like NLTK for smarter matching

---

## 🛠️ Tech Stack

- **Language:** Python 3.6+
- **Libraries:** `datetime` (standard library only)
- **Interface:** Command-line terminal

---

## 📄 License

Free to use for educational and internship purposes.