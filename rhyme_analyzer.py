import unicodedata
import re
from collections import Counter

# ---------------------------------------------------------------------------
# 1. Bengali Stopwords & Poetic Motif Lexicon
# ---------------------------------------------------------------------------
BENGALI_STOPWORDS = {
    "আর", "ও", "বা", "কিন্তু", "তবে", "যে", "সে", "এই", "ওই", "সেই",
    "আমি", "তুমি", "তুই", "আপনি", "আমরা", "তোমরা", "তারা", "ওরা", "আমার",
    "তোমার", "তার", "তাদের", "আমাদের", "তোমাদের", "এ", "তা", "কি", "কী",
    "না", "নয়", "নেই", "ছিল", "আছে", "হয়", "হয়ে", "হবে", "করে", "করি",
    "করো", "থেকে", "দিয়ে", "নিয়ে", "জন্য", "সাথে", "মতো", "যেন", "শুধু",
    "এক", "কোনো", "কোন", "সব", "খুব", "আজ", "কাল", "এখন", "তখন", "যখন",
}

MOTIF_CATEGORIES = {
    "Nature & Sky": {
        "বৃষ্টি", "মেঘ", "আকাশ", "তারা", "চাঁদ", "সূর্য", "হাওয়া", "বাতাস",
        "নদী", "সাগর", "ঢেউ", "ফুল", "পাতা", "পলাশ", "শিমুল", "বসন্ত",
        "শরৎ", "রাত", "ভোর", "সন্ধ্যা", "দিন", "রোদ", "ছায়া", "অরণ্য", "পাখি"
    },
    "Emotion & Inner Self": {
        "মন", "হৃদয়", "প্রাণ", "ভালোবাসা", "প্রেম", "কষ্ট", "ব্যথা", "দুঃখ",
        "সুখ", "হাসি", "কান্না", "অশ্রু", "স্বপ্ন", "আশা", "স্মৃতি", "একাকী",
        "নীরব", "বিরহ", "মিলন", "আকুল", "ভয়", "শান্তি", "রাগ", "অভিমান"
    },
    "Breath, Body & Presence": {
        "নিঃশ্বাস", "শ্বাস", "চোখ", "হাত", "স্পর্শ", "কথা", "গলা", "সুর",
        "গান", "ছবি", "নাম", "পথ", "পা", "ছোঁয়া", "ঘুম", "জাগা", "ডাক"
    },
    "Time & Memory": {
        "সময়", "ক্ষণ", "মুহূর্ত", "যুগ", "অতীত", "ভবিষ্যৎ", "চিরদিন", "ফিরে",
        "হারিয়ে", "পুরোনো", "নতুন", "শেষ", "শুরু", "অন্ত", "অনন্ত"
    },
}

PUNCT_REGEX = re.compile(r"[।,;:!?\"'()\[\]{}\-—–…./\\|`~@#$%^&*_+=<>0-9০-৯]+")


# ---------------------------------------------------------------------------
# 2. Bengali Unicode Normalization & Tokenization
# ---------------------------------------------------------------------------
def normalize_bengali(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u200c", "").replace("\u200d", "")
    text = text.replace("ৰ", "র").replace("ৱ", "ব")
    return text.strip()


def clean_line(line: str) -> str:
    line = normalize_bengali(line)
    line = PUNCT_REGEX.sub(" ", line)
    return re.sub(r"\s+", " ", line).strip()


def tokenize(text: str) -> list[str]:
    cleaned = clean_line(text)
    return [tok for tok in cleaned.split(" ") if tok]


# ---------------------------------------------------------------------------
# 3. Phonetic / Suffix Key & Rhyme Scheme Detection
# ---------------------------------------------------------------------------
def get_rhyme_key(word: str) -> str:
    word = normalize_bengali(word)
    if not word:
        return ""

    # Handle multi-codepoint Bengali characters first
    word = word.replace("ঢ়", "ড়")

    # Soft phonetic folding for Bengali end-rhymes (single-character keys only)
    folding = str.maketrans({
        "ঈ": "ই", "ী": "ি",
        "ঊ": "উ", "ূ": "ু",
        "ণ": "ন",
        "ষ": "স", "শ": "স",
        "য": "জ",
        "ৎ": "ত",
        "ঁ": "",
    })
    folded = word.translate(folding).rstrip("্")

    if len(folded) <= 2:
        return folded
    return folded[-2:] if len(folded) == 3 else folded[-3:]


def detect_rhyme_scheme(lyrics: str) -> dict:
    raw_lines = [ln.strip() for ln in lyrics.splitlines() if ln.strip()]
    analysis = []
    key_to_label = {}
    label_ord = ord("A")
    scheme_letters = []

    for idx, raw in enumerate(raw_lines, start=1):
        tokens = tokenize(raw)
        if not tokens:
            continue
        end_word = tokens[-1]
        rhyme_key = get_rhyme_key(end_word)

        if rhyme_key not in key_to_label:
            key_to_label[rhyme_key] = chr(label_ord)
            label_ord += 1
            if label_ord > ord("Z"):
                label_ord = ord("a")

        label = key_to_label[rhyme_key]
        scheme_letters.append(label)
        analysis.append({
            "line_no": idx,
            "line": raw,
            "end_word": end_word,
            "rhyme_key": rhyme_key,
            "label": label,
        })

    rhyme_groups = {}
    for item in analysis:
        rhyme_groups.setdefault(item["label"], []).append(item["end_word"])

    return {
        "scheme": "".join(scheme_letters),
        "lines": analysis,
        "groups": {k: list(dict.fromkeys(v)) for k, v in rhyme_groups.items() if len(set(v)) > 1},
    }


# ---------------------------------------------------------------------------
# 4. Motif & Keyword Extraction
# ---------------------------------------------------------------------------
def extract_motifs(lyrics: str, top_n: int = 8) -> dict:
    tokens = tokenize(lyrics)
    content_tokens = [t for t in tokens if t not in BENGALI_STOPWORDS and len(t) > 1]
    freq = Counter(content_tokens)

    matched_categories = {}
    for category, lexicon in MOTIF_CATEGORIES.items():
        hits = [(word, count) for word, count in freq.items() if word in lexicon]
        if hits:
            hits.sort(key=lambda x: x[1], reverse=True)
            matched_categories[category] = hits

    return {
        "total_words": len(tokens),
        "unique_content_words": len(freq),
        "top_keywords": freq.most_common(top_n),
        "motifs": matched_categories,
    }