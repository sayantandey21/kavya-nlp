import streamlit as st
import pandas as pd
import plotly.express as px

from rhyme_analyzer import detect_rhyme_scheme, extract_motifs
from nlp_engine import classify_overall_mood, compute_emotional_arc

st.set_page_config(
    page_title="KavyaNLP — Bengali Lyric Analyzer",
    page_icon="🎵",
    layout="wide",
)

SAMPLE_LYRICS = """পলাশ রাঙা বনের ধারে মনটা শুধু হারায়,
বৃষ্টি ভেজা রাতের আকাশ তারার আলো ছড়ায়।
নিঃশ্বাস আমার বলে কানে স্মৃতির কথা আজও,
স্বপ্ন হয়ে চুপটি করে আমার মনে সাজো।
নদীর ঢেউয়ে ভাসে সময়, ফেরে না আর দিন,
ভালোবাসা রয়ে গেল তবুও অমলিন।"""

st.title("🎵 KavyaNLP — Bengali Lyric Mood & Rhyme Analyzer")
st.caption(
    "Hybrid AI/ML + linguistic tool combining a multilingual transformer "
    "(mDeBERTa-v3) with Bengali Unicode normalization, rhyme detection, and motif extraction."
)

# Sidebar controls
with st.sidebar:
    st.header("⚙️ Settings")
    run_ai = st.checkbox("Run AI Mood & Arc Analysis", value=True)
    st.info(
        "**Tip:** Uncheck AI analysis if you want instant rhyme & motif results "
        "without waiting for the transformer model on CPU."
    )
    if st.button("Load Sample Bengali Lyrics"):
        st.session_state["lyrics_input"] = SAMPLE_LYRICS

# Main input box
lyrics = st.text_area(
    "Paste Bengali lyrics or poetry below:",
    value=st.session_state.get("lyrics_input", SAMPLE_LYRICS),
    height=180,
    key="lyrics_input",
)

if st.button("🔍 Analyze Lyrics", type="primary"):
    if not lyrics.strip():
        st.warning("Please paste some Bengali lyrics first.")
        st.stop()

    # 1. Fast Linguistic Analysis (Rhyme + Motifs)
    rhyme_data = detect_rhyme_scheme(lyrics)
    motif_data = extract_motifs(lyrics)

    col1, col2, col3 = st.columns(3)
    col1.metric("Rhyme Scheme", rhyme_data["scheme"] or "—")
    col2.metric("Total Words", motif_data["total_words"])
    col3.metric("Unique Content Words", motif_data["unique_content_words"])

    st.divider()

    # 2. AI Mood & Emotional Arc (Optional toggle)
    if run_ai:
        with st.spinner("Analyzing emotional tone with multilingual transformer..."):
            moods = classify_overall_mood(lyrics)
            arc = compute_emotional_arc(lyrics)

        c_left, c_right = st.columns(2)

        with c_left:
            st.subheader("🎭 Mood Classification")
            mood_df = pd.DataFrame(moods)
            fig_mood = px.bar(
                mood_df,
                x="score",
                y="mood",
                orientation="h",
                text="score",
                labels={"score": "Confidence (%)", "mood": ""},
                color="score",
                color_continuous_scale="Teal",
            )
            fig_mood.update_layout(yaxis={"categoryorder": "total ascending"}, showlegend=False)
            st.plotly_chart(fig_mood, use_container_width=True)

        with c_right:
            st.subheader("📈 Line-by-Line Emotional Arc")
            arc_df = pd.DataFrame(arc)
            fig_arc = px.line(
                arc_df,
                x="line_no",
                y="score",
                markers=True,
                hover_data=["text"],
                labels={"line_no": "Line", "score": "Longing (-1) ↔ Warmth (+1)"},
            )
            fig_arc.add_hline(y=0, line_dash="dash", line_color="gray")
            fig_arc.update_layout(yaxis_range=[-1.1, 1.1])
            st.plotly_chart(fig_arc, use_container_width=True)

        st.divider()

    # 3. Rhyme Breakdown & Motifs
    r_col, m_col = st.columns(2)

    with r_col:
        st.subheader("🔤 Rhyme Structure")
        rhyme_rows = [
            {
                "Line": f"L{item['line_no']}",
                "Tag": item["label"],
                "End Word": item["end_word"],
                "Rhyme Key": item["rhyme_key"],
                "Lyric": item["line"],
            }
            for item in rhyme_data["lines"]
        ]
        st.dataframe(pd.DataFrame(rhyme_rows), use_container_width=True, hide_index=True)

    with m_col:
        st.subheader("🌿 Poetic Motifs & Imagery")
        if motif_data["motifs"]:
            for cat, hits in motif_data["motifs"].items():
                words = ", ".join(f"**{w}** ({c})" for w, c in hits)
                st.markdown(f"- **{cat}:** {words}")
        else:
            st.write("No lexicon motifs matched yet.")

        st.subheader("🔥 Top Keywords")
        kw_df = pd.DataFrame(motif_data["top_keywords"], columns=["Word", "Count"])
        st.dataframe(kw_df, use_container_width=True, hide_index=True)