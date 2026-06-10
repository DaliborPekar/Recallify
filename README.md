# Recallify

Recallify is a Python command-line study tool designed to help users memorize and retain information using active recall and a simple weighted repetition system.

Instead of passive studying, Recallify focuses on repeated self-testing and adaptive review of weaker topics.

---

## Features

* Add custom question–answer pairs
* Multiple study modes:

  * Study Mode (step-by-step review)
  * Recall Mode (weighted random questioning)
  * Hard Mode (focus only on difficult questions)
* Rating system for tracking difficulty:

  * Easy (e)
  * Medium (m)
  * Hard (h)
* Weighted recall system that prioritizes harder questions
* Statistics overview (progress tracking)
* Persistent storage using JSON and text files

---

## How It Works

Recallify stores questions and user ratings locally. During study sessions, questions rated as harder appear more frequently, helping reinforce weaker knowledge areas.

The system simulates a simplified spaced repetition mechanism by adjusting question frequency based on performance feedback.

---

## Requirements

* Python 3.x

No external libraries required.

---

## How to Run

```bash
python main.py
```

Make sure the following files are in the same directory:

* `questions.txt`
* `ratings.json` (optional, will be created automatically)

---

## Project Structure

```
Recallify/
│
├── main.py
├── questions.txt
├── ratings.json
└── README.md
```

---

## Future Improvements

* GUI version (Tkinter or web app)
* Better spaced repetition algorithm (Anki-like scheduling)
* Question categories/tags
* Import/export decks
* Improved data structure (replace text storage with database)

---

## Purpose

This project was built as a personal learning tool to improve programming skills and study efficiency using active recall techniques.

---

## Notes

This is an early-stage project built for learning purposes. Code structure and features may evolve over time.

---

## Author

Built by a student learning programming and software development.
