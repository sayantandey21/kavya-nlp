# 🎵 KavyaNLP — Bengali Lyric Mood & Rhyme Analyzer

A hybrid AI/ML and linguistic NLP web app that analyzes Bengali song lyrics and poetry for **emotional mood**, **line-by-line emotional arc**, **rhyme scheme**, and **recurring poetic motifs**.

🔗 **Live Demo:** [kavya-nlp-dey-s.streamlit.app](https://kavya-nlp-dey-s.streamlit.app)

---

## ✨ Features
- **Zero-Shot Mood Classification:** Uses the multilingual Transformer `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` to score Bengali lyrics across moods (*Melancholic / Viraha, Romantic, Nostalgic, Hopeful, Energetic*).
- **Line-by-Line Emotional Arc:** Plots how the song's sentiment shifts from longing (`-1`) to warmth (`+1`) across each line using Plotly.
- **Bengali Rhyme Scheme Detector:** Normalizes Bengali Unicode (NFC), applies phonetic folding (e.g., শ/ষ/স, ণ/ন, ই/ঈ), and maps end-rhymes (`AABB`, `ABAB`, etc.).
- **Poetic Motif & Keyword Extraction:** Highlights recurring themes across Nature, Emotion, Presence, and Time with stopword filtering.

## 🛠️ Tech Stack
- **Frontend / App:** Streamlit, Plotly, Pandas
- **AI / ML:** Hugging Face `transformers`, PyTorch (`mDeBERTa-v3`)
- **Linguistic Engine:** Pure Python (`unicodedata`, `re`, `collections`)

## 🚀 Run Locally
```bash
git clone [https://github.com/sayantandey21/kavya-nlp.git](https://github.com/sayantandey21/kavya-nlp.git)
cd kavya-nlp
python -m pip install -r requirements.txt
python -m streamlit run app.py
