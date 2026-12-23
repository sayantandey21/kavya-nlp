from transformers import pipeline
import streamlit as st

MODEL_NAME = "MoritzLaurer/mDeBERTa-v3-base-mnli-xnli"

MOOD_LABELS = [
    "melancholic and longing",
    "romantic and affectionate",
    "nostalgic and reflective",
    "hopeful and uplifting",
    "energetic and joyful",
]

# Short display labels for cleaner charts
LABEL_MAP = {
    "melancholic and longing": "Melancholic / Viraha",
    "romantic and affectionate": "Romantic",
    "nostalgic and reflective": "Nostalgic / Reflective",
    "hopeful and uplifting": "Hopeful",
    "energetic and joyful": "Energetic / Joyful",
}

ARC_LABELS = ["sadness and longing", "warmth and hope"]


@st.cache_resource(show_spinner="Loading multilingual NLP model (first run only)...")
def load_classifier():
    """Loads the zero-shot classification pipeline once and caches it."""
    return pipeline("zero-shot-classification", model=MODEL_NAME)


def classify_overall_mood(lyrics: str) -> list[dict]:
    """Classifies the overall mood of the full Bengali lyrics."""
    classifier = load_classifier()
    result = classifier(lyrics, candidate_labels=MOOD_LABELS, multi_label=True)
    return [
        {
            "mood": LABEL_MAP.get(label, label),
            "score": round(score * 100, 1),
        }
        for label, score in zip(result["labels"], result["scores"])
    ]


def compute_emotional_arc(lyrics: str) -> list[dict]:
    """
    Scores each non-empty line on a -1.0 (melancholic/longing) to +1.0 (warm/hopeful)
    scale to visualize how the song's emotion shifts line by line.
    """
    classifier = load_classifier()
    lines = [ln.strip() for ln in lyrics.splitlines() if ln.strip()]
    arc = []

    for idx, line in enumerate(lines, start=1):
        res = classifier(line, candidate_labels=ARC_LABELS, multi_label=False)
        scores = dict(zip(res["labels"], res["scores"]))
        # Convert probability pair to a -1 to +1 sentiment/mood index
        polarity = round(scores["warmth and hope"] - scores["sadness and longing"], 3)
        arc.append({
            "line_no": f"L{idx}",
            "text": line,
            "score": polarity,
        })
    return arc