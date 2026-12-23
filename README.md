<div align="center">

# 🎵 KavyaNLP
### Bengali Song / Lyric Mood & Rhyme Analyzer

**A hybrid AI/ML & linguistic NLP web application that decodes the emotional tone, arc, rhyme structure, and poetic imagery of Bengali lyrics and poetry.**

<br />

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://kavya-nlp-dey-s.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Hugging Face](https://img.shields.io/badge/Model-mDeBERTa--v3-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

<br />

[🚀 Try Live App](https://kavya-nlp-dey-s.streamlit.app) • [✨ Features](#-key-features) • [🏗️ Architecture](#️-how-it-works) • [💻 Run Locally](#-run-locally)

</div>

---

## 🌟 Overview

Most beginner NLP projects stop at English sentiment analysis. **KavyaNLP** tackles a **low-resource/multilingual script (Bengali)** by combining **deep learning** (zero-shot Transformer classification) with **custom linguistic algorithms** (Unicode normalization, phonetic end-rhyme folding, and motif extraction).

Paste any Bengali song verse or poem and immediately get:
- Semantic mood probabilities powered by a multilingual Transformer
- A line-by-line emotional arc graph from longing to warmth
- Automated rhyme scheme mapping (`AABB`, `ABAB`, etc.)
- Recurring poetic imagery and keyword counts

---

## ✨ Key Features

| Feature | Engine | What It Does |
| :--- | :--- | :--- |
| **🎭 Mood Classification** | `mDeBERTa-v3` (Zero-Shot) | Classifies lyrics across *Melancholic / Viraha, Romantic, Nostalgic, Hopeful,* and *Energetic* with confidence scores. |
| **📈 Emotional Arc** | Transformer + Plotly | Scores every line on a `-1.0` (*Longing*) to `+1.0` (*Warmth*) scale to visualize how emotion shifts across the song. |
| **🔤 Rhyme Detector** | Custom Python Engine | Normalizes Bengali Unicode (`NFC`), applies phonetic folding (e.g., `শ/ষ/স`, `ণ/ন`, `ই/ঈ`, `উ/ঊ`), and maps end-rhymes. |
| **🌿 Poetic Motifs** | Stopword + Lexicon NLP | Filters Bengali stopwords and highlights imagery across *Nature & Sky, Emotion, Breath/Presence,* and *Time & Memory*. |
| **⚡ Dual-Mode Toggle** | Streamlit UI | Toggle off AI analysis in the sidebar for instant linguistic & rhyme results on CPU-constrained environments. |

---

## 🏗️ How It Works

```text
  Bengali Lyrics Input
          │
          ├──────────────────────────────────────┐
          ▼                                      ▼
  [Linguistic Engine]                       [AI/ML Engine]
  rhyme_analyzer.py                         nlp_engine.py
  • NFC Unicode Normalization               • Hugging Face Zero-Shot Pipeline
  • Phonetic Folding & Suffix Key           • MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
  • Rhyme Scheme Grouping (A, B, C...)      • Overall Mood Probability Scoring
  • Stopword Filtering & Motif Extraction   • Line-by-Line Emotional Polarity (-1 to +1)
          │                                      │
          └──────────────────┬───────────────────┘
                             ▼
                Interactive Streamlit UI
                (app.py + Plotly Charts)
