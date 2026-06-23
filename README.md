# 🎯 AI Recommendation System

A simple content-based recommendation system built with pure Python. Takes user interests as input and recommends movies, books, music, or games based on tag matching and scoring.

## How It Works

1. User enters interests (e.g. `action, sci-fi, adventure`)
2. System scores every item by counting how many tags match
3. Top 5 matches are returned, ranked by match percentage

## Run

```bash
python recommender.py
```

No installs needed — standard library only.

## Example

```
Your interests: sci-fi, adventure, action
Category: movie

1. Avengers: Endgame  [MOVIE]   Match: 100%  |  Matched tags: action, adventure, sci-fi
2. Inception          [MOVIE]   Match: 66%   |  Matched tags: sci-fi, action
3. Interstellar       [MOVIE]   Match: 66%   |  Matched tags: sci-fi, adventure
```

## Categories

Movies, Books, Music, Games — or search all at once.

## Project Structure

```
.
├── recommender.py     # main program
├── README.md
├── requirements.txt    # empty — no external deps
└── .gitignore
```

## Key Concepts

- **Content-based filtering** — match user preferences to item tags
- **Scoring** — count overlapping tags, rank by score
- **Pattern matching** — keyword similarity without ML libraries

## Requirements

- Python 3.7+
