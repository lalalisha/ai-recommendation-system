"""
AI Recommendation System
------------------------
A simple content-based recommendation system that matches
user preferences to items using keyword scoring.

Compatible with Python 3.7+
No external libraries required.
"""

# ── Item Database ─────────────────────────────────────────────────────────────

ITEMS = [
    {
        "title": "Inception",
        "type": "movie",
        "tags": ["sci-fi", "thriller", "mind-bending", "action", "dreams"],
    },
    {
        "title": "The Dark Knight",
        "type": "movie",
        "tags": ["action", "thriller", "superhero", "crime", "drama"],
    },
    {
        "title": "Interstellar",
        "type": "movie",
        "tags": ["sci-fi", "space", "drama", "mind-bending", "adventure"],
    },
    {
        "title": "The Notebook",
        "type": "movie",
        "tags": ["romance", "drama", "love", "emotional"],
    },
    {
        "title": "Avengers: Endgame",
        "type": "movie",
        "tags": ["action", "superhero", "adventure", "sci-fi"],
    },
    {
        "title": "The Great Gatsby",
        "type": "book",
        "tags": ["classic", "romance", "drama", "literature", "tragedy"],
    },
    {
        "title": "Dune",
        "type": "book",
        "tags": ["sci-fi", "adventure", "fantasy", "epic", "space"],
    },
    {
        "title": "Atomic Habits",
        "type": "book",
        "tags": ["self-help", "productivity", "motivation", "psychology"],
    },
    {
        "title": "Harry Potter",
        "type": "book",
        "tags": ["fantasy", "adventure", "magic", "friendship"],
    },
    {
        "title": "The Alchemist",
        "type": "book",
        "tags": ["self-help", "adventure", "motivation", "philosophy", "journey"],
    },
    {
        "title": "Blinding Lights",
        "type": "music",
        "tags": ["pop", "upbeat", "electronic", "80s-style"],
    },
    {
        "title": "Bohemian Rhapsody",
        "type": "music",
        "tags": ["rock", "classic", "epic", "emotional", "dramatic"],
    },
    {
        "title": "Shape of You",
        "type": "music",
        "tags": ["pop", "love", "upbeat", "dance"],
    },
    {
        "title": "Lose Yourself",
        "type": "music",
        "tags": ["hip-hop", "motivation", "rap", "intense"],
    },
    {
        "title": "Someone Like You",
        "type": "music",
        "tags": ["pop", "emotional", "love", "sad", "ballad"],
    },
    {
        "title": "Minecraft",
        "type": "game",
        "tags": ["adventure", "creative", "sandbox", "survival", "casual"],
    },
    {
        "title": "Among Us",
        "type": "game",
        "tags": ["social", "casual", "strategy", "multiplayer", "fun"],
    },
    {
        "title": "The Witcher 3",
        "type": "game",
        "tags": ["fantasy", "adventure", "rpg", "epic", "story"],
    },
    {
        "title": "FIFA",
        "type": "game",
        "tags": ["sports", "multiplayer", "competitive", "fun"],
    },
    {
        "title": "Cyberpunk 2077",
        "type": "game",
        "tags": ["sci-fi", "action", "rpg", "futuristic", "open-world"],
    },
]

VALID_TYPES = ["movie", "book", "music", "game", "all"]

ALL_TAGS = sorted(set(tag for item in ITEMS for tag in item["tags"]))


# ── Recommendation Engine ─────────────────────────────────────────────────────

def score_item(item: dict, preferences: list) -> int:
    """Score an item by counting how many user preferences match its tags."""
    return sum(1 for pref in preferences if pref in item["tags"])


def recommend(preferences: list, item_type: str = "all", top_n: int = 5) -> list:
    """
    Return top_n recommended items sorted by preference match score.
    Filters by item_type if not 'all'.
    """
    pool = ITEMS if item_type == "all" else [i for i in ITEMS if i["type"] == item_type]

    scored = [
        (item, score_item(item, preferences))
        for item in pool
    ]

    # Sort by score descending; only include items with at least 1 match
    ranked = sorted(
        [(item, score) for item, score in scored if score > 0],
        key=lambda x: x[1],
        reverse=True,
    )

    return ranked[:top_n]


# ── Display ───────────────────────────────────────────────────────────────────

def display_recommendations(results: list, preferences: list) -> None:
    if not results:
        print("\n  No matches found for your preferences.")
        print("  Try broader interests or type 'all' for category.")
        return

    print(f"\n{'─' * 50}")
    print(f"  Top {len(results)} Recommendations for: {', '.join(preferences)}")
    print(f"{'─' * 50}")

    for rank, (item, score) in enumerate(results, start=1):
        match_pct = int((score / len(preferences)) * 100)
        matched = [t for t in item["tags"] if t in preferences]
        print(f"\n  {rank}. {item['title']}  [{item['type'].upper()}]")
        print(f"     Match: {match_pct}%  |  Matched tags: {', '.join(matched)}")
        print(f"     All tags: {', '.join(item['tags'])}")

    print(f"\n{'─' * 50}")


# ── Input Helpers ─────────────────────────────────────────────────────────────

def get_preferences() -> list:
    print("\nAvailable interest tags:")
    # Print tags in rows of 6
    for i in range(0, len(ALL_TAGS), 6):
        print("  " + "  |  ".join(ALL_TAGS[i:i + 6]))

    print("\nEnter your interests (comma-separated).")
    print("Example: action, sci-fi, adventure")

    while True:
        raw = input("\nYour interests: ").strip()
        if not raw:
            print("  Please enter at least one interest.")
            continue

        prefs = [p.strip().lower() for p in raw.split(",") if p.strip()]
        valid = [p for p in prefs if p in ALL_TAGS]
        invalid = [p for p in prefs if p not in ALL_TAGS]

        if invalid:
            print(f"  Unknown tags (ignored): {', '.join(invalid)}")

        if not valid:
            print("  No valid tags found. Please pick from the list above.")
            continue

        return valid


def get_item_type() -> str:
    print(f"\nFilter by category? Options: {', '.join(VALID_TYPES)}")
    while True:
        choice = input("Category (or press Enter for 'all'): ").strip().lower()
        if choice == "":
            return "all"
        if choice in VALID_TYPES:
            return choice
        print(f"  Invalid choice. Pick from: {', '.join(VALID_TYPES)}")


# ── Main Loop ─────────────────────────────────────────────────────────────────

def main():
    print("=" * 50)
    print("    AI Recommendation System")
    print("=" * 50)
    print("Tell me your interests and I'll recommend")
    print("movies, books, music, or games for you!")

    while True:
        preferences = get_preferences()
        item_type = get_item_type()

        results = recommend(preferences, item_type, top_n=5)
        display_recommendations(results, preferences)

        again = input("\nGet more recommendations? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThanks for using the Recommendation System. Goodbye!")
            break


if __name__ == "__main__":
    main()
