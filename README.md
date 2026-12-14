# Python Algorithms Playground

A collection of 12 foundational Python algorithms and utilities paired with an interactive **Flask web playground** so every script can be tested live in the browser without installing Python locally.

**Live Demo:** [https://domisplaying-algorithms.onrender.com/](https://domisplaying-algorithms.onrender.com/)

## Context

Originally written during Temasek Polytechnic (**Data Structures & Algorithms / DSAG**) and expanded through ongoing Computer Science study to practice algorithmic problem-solving, recursion, sorting, string manipulation, and Python standard library utilities.

## Technologies Used

| Layer | Technologies |
| --- | --- |
| **Core Algorithms** | Python 3, `ast`, `math`, `random`, `collections`, `pathlib`, `turtle` |
| **Web Backend** | Flask, Gunicorn (production WSGI server) |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript (`fetch`), inline SVG rendering |
| **Deployment & Hosting** | Render (Free-tier Web Service via [`render.yaml`](render.yaml) Blueprint) |

## How It Works

### 1. Interactive Flask Playground (`app.py` & `templates/index.html`)
- Serves a dark-themed single-page runner with dedicated controls and `/api/run/<algorithm>` JSON endpoints for all 12 scripts:
  1. **`bubble_sorting.py`** — Traces pass comparisons and adjacent swaps alongside time-complexity notes.
  2. **`selection_sorting.py`** — Steps through finding the minimum remaining element and building the sorted output.
  3. **`calculator.py`** — Uses a safe Python `ast` arithmetic evaluator (`+`, `-`, `*`, `/`, `//`, `%`, `**`) in the web API instead of unrestricted `eval()`.
  4. **`clock.py`** — Simulates 24-hour `HH:MM:SS` ticking and midnight rollover.
  5. **`japanese_character.py`** — Replays the exact Python `turtle` stroke coordinates and headings for the Hiragana character **い** into an inline SVG canvas.
  6. **`list_+_ist.py`** — Reverses digit arrays, zero-pads unequal lengths, and adds arbitrarily large numbers with carry propagation.
  7. **`longest_streak.py`** — Computes the highest character occurrence frequency in a string.
  8. **`password_generator.py`** — Randomly samples unique characters across lowercase letters, digits, and special symbols.
  9. **`phone_number.py`** — Recursively backtracks T9 keypad letter combinations for digits `2–9` (capped safely to 200 preview items per web request for 8-digit inputs).
  10. **`shuffled_quiz.py`** — Reads `data/quiz.csv`, shuffles both questions and answer options, and grades interactively.
  11. **`vowel_counter.py`** — Counts vowel occurrences across any word or phrase.
  12. **`word_freq.py`** — Strips punctuation and English stop words (`data/stop_words_english.txt`) to rank the top 10 most frequent words.

### 2. Standalone CLI Scripts
- Every original `.py` script remains directly runnable from the terminal. Hardcoded local paths in `shuffled_quiz.py` and `word_freq.py` were updated to relative `Path(__file__).parent / "data"` assets (`data/quiz.csv`, `data/sample_book.txt`, `data/stop_words_english.txt`).

## Deployment on Render

This project is configured for **Render** using [`render.yaml`](render.yaml) and [`Procfile`](Procfile):

- **Runtime:** Python `3.12.8` (Render Free Web Service)
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 2 app:app`

Want to deploy your own copy? Use Render's Blueprint deploy link:  
[Deploy to Render](https://render.com/deploy?repo=https://github.com/domisplaying/algorithms)

## Project Structure

```text
algorithms/
├── app.py                  # Flask server & 12 /api/run/* endpoints
├── templates/
│   └── index.html          # Interactive web playground UI
├── data/
│   ├── quiz.csv            # Question bank for shuffled_quiz.py
│   ├── sample_book.txt     # Sample corpus for word_freq.py
│   └── stop_words_english.txt
├── bubble_sorting.py
├── calculator.py
├── clock.py
├── japanese_character.py
├── list_+_ist.py
├── longest_streak.py
├── password_generator.py
├── phone_number.py
├── selection_sorting.py
├── shuffled_quiz.py
├── vowel_counter.py
├── word_freq.py
├── requirements.txt
├── Procfile
└── render.yaml
```

## Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/domisplaying/algorithms.git
   cd algorithms
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. Start the Flask playground:
   ```bash
   python app.py
   ```
   Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser, or run any individual script directly via `python bubble_sorting.py`.
