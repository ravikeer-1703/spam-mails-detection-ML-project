import html

import pandas as pd
import plotly.express as px
import requests
import streamlit as st
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Spam Mail Detection",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = "http://127.0.0.1:8000"
# API_URL = "http://backend:8000"

# from dotenv import load_dotenv
# load_dotenv()

# API_URL = (os.getenv("API_URL") or  "http://127.0.0.1:8000")



# Palette
INDIGO = "#4F46E5"
VIOLET = "#7C3AED"
PINK = "#EC4899"
CYAN = "#06B6D4"
AMBER = "#F59E0B"
SPAM_RED = "#F43F5E"
HAM_GREEN = "#10B981"
INK = "#1E1B4B"
MUTED = "#6B7280"


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --indigo: #4F46E5;
    --violet: #7C3AED;
    --pink: #EC4899;
    --cyan: #06B6D4;
    --amber: #F59E0B;
    --spam: #F43F5E;
    --ham: #10B981;
    --ink: #1E1B4B;
    --muted: #6B7280;
    --line: #E4E7F5;
}

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* ---------- App background ---------- */
.stApp {
    background:
        radial-gradient(900px 400px at 100% 0%, rgba(236,72,153,0.10), transparent 60%),
        radial-gradient(900px 500px at 0% 0%, rgba(79,70,229,0.10), transparent 60%),
        #F5F6FD;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1E1B4B 0%, #312E81 55%, #5B21B6 100%);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.18);
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 12px;
    letter-spacing: 0.08em;
    opacity: 0.7;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
    gap: 6px;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 12px;
    padding: 10px 14px;
    width: 100%;
    transition: background 0.15s ease;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:hover {
    background: rgba(255,255,255,0.16);
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(90deg, #EC4899, #8B5CF6);
    border-color: transparent;
    box-shadow: 0 6px 18px rgba(236,72,153,0.35);
}

.side-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 4px;
}

.side-logo {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: linear-gradient(135deg, #EC4899, #F59E0B);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
}

.side-title {
    font-size: 20px;
    font-weight: 800;
    line-height: 1.1;
}

.side-sub {
    font-size: 12px;
    opacity: 0.75;
}

.side-info {
    background: rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 6px 14px;
}

.side-row {
    display: flex;
    justify-content: space-between;
    padding: 9px 0;
    font-size: 13px;
    border-bottom: 1px solid rgba(255,255,255,0.10);
}

.side-row:last-child {
    border-bottom: none;
}

.side-row span:first-child {
    opacity: 0.7;
}

.side-row span:last-child {
    font-weight: 700;
}

/* ---------- Hero banner ---------- */
.hero {
    background: linear-gradient(120deg, #4F46E5 0%, #7C3AED 50%, #EC4899 100%);
    border-radius: 20px;
    padding: 30px 34px;
    margin-bottom: 26px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    box-shadow: 0 14px 34px rgba(124,58,237,0.28);
    position: relative;
    overflow: hidden;
}

.hero::after {
    content: "";
    position: absolute;
    right: -60px;
    top: -60px;
    width: 220px;
    height: 220px;
    border-radius: 50%;
    background: rgba(255,255,255,0.12);
}

.hero-title {
    font-size: 30px;
    font-weight: 800;
    color: #FFFFFF;
    margin: 0 0 6px 0;
}

.hero-sub {
    font-size: 15px;
    color: rgba(255,255,255,0.88);
    margin: 0;
}

.hero-icon {
    font-size: 54px;
    position: relative;
    z-index: 1;
}

/* ---------- Section heading ---------- */
.section-title {
    font-size: 20px;
    font-weight: 800;
    color: var(--ink);
    margin: 28px 0 14px 0;
    display: flex;
    align-items: center;
    gap: 10px;
}

.section-title::before {
    content: "";
    width: 6px;
    height: 22px;
    border-radius: 4px;
    background: linear-gradient(180deg, #4F46E5, #EC4899);
}

/* ---------- Cards ---------- */
.card {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 4px 18px rgba(79,70,229,0.06);
    height: 100%;
}

.stat-card {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 20px 22px;
    box-shadow: 0 4px 18px rgba(79,70,229,0.06);
    border-top: 5px solid var(--accent, #4F46E5);
    height: 100%;
}

.stat-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.stat-label {
    color: var(--muted);
    font-size: 13px;
    font-weight: 600;
}

.stat-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    background: var(--accent-soft, #EEF2FF);
}

.stat-value {
    color: var(--ink);
    font-size: 30px;
    font-weight: 800;
    margin-top: 10px;
    line-height: 1.1;
}

.stat-note {
    color: var(--muted);
    font-size: 12px;
    margin-top: 4px;
}

/* ---------- Status pills ---------- */
.status-card {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 18px 20px;
    display: flex;
    align-items: center;
    gap: 14px;
    box-shadow: 0 4px 18px rgba(79,70,229,0.06);
}

.status-dot {
    width: 14px;
    height: 14px;
    border-radius: 50%;
    flex-shrink: 0;
}

.status-dot.on {
    background: var(--ham);
    box-shadow: 0 0 0 6px rgba(16,185,129,0.18);
}

.status-dot.off {
    background: var(--spam);
    box-shadow: 0 0 0 6px rgba(244,63,94,0.18);
}

.status-name {
    font-weight: 700;
    color: var(--ink);
    font-size: 15px;
}

.status-text {
    font-size: 13px;
    color: var(--muted);
}

/* ---------- Feature / step cards ---------- */
.feature-title {
    font-weight: 800;
    color: var(--ink);
    font-size: 16px;
    margin: 10px 0 4px 0;
}

.feature-text {
    color: var(--muted);
    font-size: 14px;
    line-height: 1.55;
}

.badge {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
}

.intro-text {
    color: #374151;
    font-size: 16px;
    line-height: 1.7;
}

.tag {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
}

.tag-spam { background: #FFE4E9; color: #BE123C; }
.tag-ham  { background: #D1FAE5; color: #047857; }

/* ---------- Prediction result ---------- */
.spam-result, .ham-result {
    border-radius: 16px;
    padding: 26px 20px;
    text-align: center;
    font-weight: 800;
    font-size: 26px;
    color: #FFFFFF;
    height: 100%;
}

.spam-result {
    background: linear-gradient(135deg, #F43F5E, #FB923C);
    box-shadow: 0 12px 28px rgba(244,63,94,0.30);
}

.ham-result {
    background: linear-gradient(135deg, #10B981, #06B6D4);
    box-shadow: 0 12px 28px rgba(16,185,129,0.30);
}

.result-caption {
    font-size: 13px;
    font-weight: 500;
    opacity: 0.9;
    margin-top: 4px;
}

.conf-track {
    background: #E5E7EB;
    border-radius: 999px;
    height: 14px;
    overflow: hidden;
    margin-top: 8px;
}

.conf-fill {
    height: 100%;
    border-radius: 999px;
}

.conf-head {
    display: flex;
    justify-content: space-between;
    color: var(--ink);
    font-weight: 700;
    font-size: 14px;
}

/* ---------- Native widgets ---------- */
div.stButton > button {
    background: linear-gradient(90deg, #4F46E5, #7C3AED);
    color: #FFFFFF;
    border-radius: 12px;
    border: none;
    padding: 12px 26px;
    font-weight: 700;
    box-shadow: 0 8px 20px rgba(79,70,229,0.30);
    transition: transform 0.12s ease, box-shadow 0.12s ease;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #4338CA, #6D28D9);
    color: #FFFFFF;
    transform: translateY(-1px);
    box-shadow: 0 12px 26px rgba(79,70,229,0.38);
}

div.stButton > button:focus:not(:active) {
    color: #FFFFFF;
    border: none;
}

[data-testid="stDownloadButton"] button {
    background: linear-gradient(90deg, #10B981, #06B6D4);
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 12px 26px;
    font-weight: 700;
    box-shadow: 0 8px 20px rgba(16,185,129,0.30);
}

[data-testid="stDownloadButton"] button:hover {
    color: #FFFFFF;
    filter: brightness(0.95);
}

.stTextArea textarea {
    background: #FFFFFF;
    border: 1.5px solid var(--line);
    border-radius: 14px;
    font-size: 15px;
}

.stTextArea textarea:focus {
    border-color: var(--violet);
    box-shadow: 0 0 0 3px rgba(124,58,237,0.18);
}

[data-testid="stFileUploader"] section {
    background: #FFFFFF;
    border: 2px dashed var(--violet);
    border-radius: 16px;
    padding: 18px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #FFFFFF;
    padding: 6px;
    border-radius: 14px;
    border: 1px solid var(--line);
    width: fit-content;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    padding: 8px 18px;
    font-weight: 700;
    color: var(--muted);
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #4F46E5, #EC4899);
    color: #FFFFFF !important;
}

.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {
    display: none;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
}

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 14px;
}

[data-testid="stAlert"] {
    border-radius: 14px;
}

hr {
    border-color: var(--line);
}
</style>
""",
    unsafe_allow_html=True,
)


# ==========================================
# UI HELPERS
# ==========================================

def hero(title, subtitle, icon):
    st.markdown(
        f"""
        <div class="hero">
            <div>
                <div class="hero-title">{title}</div>
                <p class="hero-sub">{subtitle}</p>
            </div>
            <div class="hero-icon">{icon}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(title):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def stat_card(label, value, icon, accent, soft, note=""):
    note_html = f'<div class="stat-note">{note}</div>' if note else ""
    st.markdown(
        f"""
        <div class="stat-card" style="--accent:{accent}; --accent-soft:{soft};">
            <div class="stat-top">
                <div class="stat-label">{label}</div>
                <div class="stat-icon">{icon}</div>
            </div>
            <div class="stat-value">{value}</div>
            {note_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def status_card(name, ok, ok_text, bad_text):
    state = "on" if ok else "off"
    text = ok_text if ok else bad_text
    st.markdown(
        f"""
        <div class="status-card">
            <div class="status-dot {state}"></div>
            <div>
                <div class="status-name">{name}</div>
                <div class="status-text">{text}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def feature_card(icon, bg, title, text):
    st.markdown(
        f"""
        <div class="card">
            <div class="badge" style="background:{bg};">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-text">{text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================
# API FUNCTIONS
# ==========================================

def check_api_health():
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return None


def predict_single_email(email):
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={"text": email},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Prediction API Error: {e}")
        return None


def predict_batch_emails(emails):
    try:
        response = requests.post(
            f"{API_URL}/predict/batch",
            json={"texts": emails},
            timeout=60,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Batch API Error: {e}")
        return None


# ==========================================
# BATCH PROCESSING FUNCTION
# ==========================================

def process_emails_in_batches(emails):
    all_results = []

    progress_bar = st.progress(0)
    status_text = st.empty()

    total_emails = len(emails)

    # API accepts maximum 100 emails per request
    batch_size = 100
    total_batches = (total_emails + batch_size - 1) // batch_size

    for i in range(0, total_emails, batch_size):
        batch = emails[i:i + batch_size]
        current_batch = (i // batch_size) + 1

        status_text.info(f"Processing batch {current_batch} of {total_batches}...")

        result = predict_batch_emails(batch)

        if result is None:
            progress_bar.empty()
            status_text.error("Processing stopped because the API request failed.")
            return None

        all_results.extend(result["results"])
        progress_bar.progress(min(len(all_results) / total_emails, 1.0))

    status_text.success(f"Successfully processed {len(all_results)} emails!")

    return all_results


# ==========================================
# RESULT STATISTICS
# ==========================================

def color_prediction(value):
    if value == "Spam":
        return "background-color: #FFE4E9; color: #BE123C; font-weight: 700;"
    if value == "Ham":
        return "background-color: #D1FAE5; color: #047857; font-weight: 700;"
    return ""


def style_chart(fig, height=320):
    fig.update_layout(
        height=height,
        margin=dict(t=10, b=10, l=10, r=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color=INK),
    )
    return fig


def show_batch_results(results):
    if not results:
        st.warning("No prediction results available.")
        return

    df = pd.DataFrame(results)

    spam_count = int((df["predicted_sentiment"] == "Spam").sum())
    ham_count = int((df["predicted_sentiment"] == "Ham").sum())
    total = len(df)
    spam_rate = (spam_count / total * 100) if total else 0

    section("📊 Prediction Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        stat_card("Total Emails", f"{total:,}", "📨", INDIGO, "#EEF2FF")
    with c2:
        stat_card("Spam Emails", f"{spam_count:,}", "🚨", SPAM_RED, "#FFE4E9")
    with c3:
        stat_card("Ham Emails", f"{ham_count:,}", "✅", HAM_GREEN, "#D1FAE5")
    with c4:
        stat_card("Spam Rate", f"{spam_rate:.1f}%", "📈", AMBER, "#FEF3C7", "of all emails")

    chart_df = pd.DataFrame({
        "Category": ["Spam", "Ham"],
        "Count": [spam_count, ham_count],
    })
    color_map = {"Spam": SPAM_RED, "Ham": HAM_GREEN}

    section("📉 Distribution")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("**Email Distribution**")
        fig = px.pie(
            chart_df,
            names="Category",
            values="Count",
            hole=0.58,
            color="Category",
            color_discrete_map=color_map,
        )
        fig.update_traces(textinfo="percent", textfont_size=14)
        fig.update_layout(legend=dict(orientation="h", y=-0.08, x=0.5, xanchor="center"))
        st.plotly_chart(style_chart(fig), use_container_width=True)

    with chart_col2:
        st.markdown("**Spam vs Ham Count**")
        fig = px.bar(
            chart_df,
            x="Category",
            y="Count",
            color="Category",
            text="Count",
            color_discrete_map=color_map,
        )
        fig.update_traces(marker_line_width=0, textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title=None, yaxis_title=None)
        fig.update_yaxes(gridcolor="#E4E7F5")
        st.plotly_chart(style_chart(fig), use_container_width=True)

    section("📋 Detailed Prediction Results")

    styled = df.style.map(color_prediction, subset=["predicted_sentiment"])
    st.dataframe(styled, use_container_width=True, hide_index=True)

    csv_data = df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Prediction Results",
        data=csv_data,
        file_name="spam_detection_results.csv",
        mime="text/csv",
    )


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:
    st.markdown(
        """
        <div class="side-brand">
            <div class="side-logo">📧</div>
            <div>
                <div class="side-title">Spam Detector</div>
                <div class="side-sub">AI-powered email classification</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    page = st.radio(
        "MAIN MENU",
        ["🏠 Dashboard", "✉️ Single Prediction", "📦 Batch Prediction"],
    )

    st.markdown("---")

    st.markdown(
        """
        <div class="side-sub" style="margin-bottom:8px; letter-spacing:0.08em;">MODEL INFORMATION</div>
        <div class="side-info">
            <div class="side-row"><span>Algorithm</span><span>Random Forest</span></div>
            <div class="side-row"><span>Vectorizer</span><span>TF-IDF</span></div>
            <div class="side-row"><span>Backend</span><span>FastAPI</span></div>
            <div class="side-row"><span>Frontend</span><span>Streamlit</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.caption("Spam Mail Detection System | v1.0")


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "🏠 Dashboard":

    hero(
        "Dashboard Overview",
        "Monitor your spam detection model and API status.",
        "📊",
    )

    health = check_api_health()

    section("🩺 System Status")

    col1, col2, col3 = st.columns(3)

    with col1:
        status_card("API", bool(health), "Online and responding", "Offline - start the FastAPI server")

    with col2:
        status_card(
            "ML Model",
            bool(health and health.get("model_loaded")),
            "Loaded and ready",
            "Not loaded",
        )

    with col3:
        status_card(
            "TF-IDF Vectorizer",
            bool(health and health.get("vectorizer_loaded")),
            "Loaded and ready",
            "Not loaded",
        )

    section("👋 Welcome to Spam Mail Detection")

    st.markdown(
        """
        <div class="card">
            <div class="intro-text">
                This application uses Natural Language Processing and Machine Learning
                to automatically classify email messages into two categories:
                <ul style="margin: 12px 0 0 0; padding-left: 20px;">
                    <li><span class="tag tag-spam">Spam</span>&nbsp; Unwanted or potentially fraudulent emails.</li>
                    <li style="margin-top: 8px;"><span class="tag tag-ham">Ham</span>&nbsp; Genuine and legitimate emails.</li>
                </ul>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    section("⚙️ How It Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        feature_card("📝", "#EEF2FF", "Input", "Paste email text or upload a CSV file.")

    with col2:
        feature_card("🧠", "#F3E8FF", "Processing", "TF-IDF turns text into features and a Random Forest classifies it.")

    with col3:
        feature_card("🎯", "#FFE4E9", "Output", "Get a Spam or Ham label with a confidence score.")


# ==========================================
# SINGLE PREDICTION PAGE
# ==========================================

elif page == "✉️ Single Prediction":

    hero(
        "Single Email Prediction",
        "Enter an email message and analyze its category.",
        "✉️",
    )

    email = st.text_area(
        "Enter Email Content",
        placeholder="Example: Congratulations! You have won a free iPhone. Click here to claim your prize.",
        height=220,
        max_chars=10000,
    )

    if st.button("🔍 Analyze Email", type="primary"):

        if not email.strip():
            st.warning("Please enter an email message.")

        else:
            with st.spinner("Analyzing email..."):
                result = predict_single_email(email)

            if result:
                prediction = result["predicted_sentiment"]
                confidence = min(max(float(result["confidence"]), 0.0), 1.0)
                is_spam = prediction == "Spam"

                section("🎯 Prediction Result")

                col1, col2 = st.columns(2)

                with col1:
                    if is_spam:
                        st.markdown(
                            '<div class="spam-result">🚨 SPAM EMAIL'
                            '<div class="result-caption">This message looks unwanted or risky</div></div>',
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            '<div class="ham-result">✅ HAM EMAIL'
                            '<div class="result-caption">This message looks legitimate</div></div>',
                            unsafe_allow_html=True,
                        )

                with col2:
                    stat_card(
                        "Prediction Confidence",
                        f"{confidence * 100:.2f}%",
                        "🎯",
                        SPAM_RED if is_spam else HAM_GREEN,
                        "#FFE4E9" if is_spam else "#D1FAE5",
                        "Model certainty for this label",
                    )

                bar = (
                    "linear-gradient(90deg, #F43F5E, #FB923C)"
                    if is_spam
                    else "linear-gradient(90deg, #10B981, #06B6D4)"
                )

                st.markdown(
                    f"""
                    <div class="card" style="margin-top: 18px;">
                        <div class="conf-head">
                            <span>Confidence Score</span>
                            <span>{confidence * 100:.1f}%</span>
                        </div>
                        <div class="conf-track">
                            <div class="conf-fill" style="width:{confidence * 100:.1f}%; background:{bar};"></div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                with st.expander("View Original Email"):
                    st.write(result["input_text"])


# ==========================================
# BATCH PREDICTION PAGE
# ==========================================

elif page == "📦 Batch Prediction":

    hero(
        "Batch Email Prediction",
        "Analyze multiple email messages manually or upload a CSV file.",
        "📦",
    )

    tab1, tab2 = st.tabs(["✍️ Manual Email Input", "📁 Upload CSV File"])

    # --------------------------------------
    # TAB 1: MANUAL INPUT
    # --------------------------------------

    with tab1:

        section("✍️ Enter Multiple Emails")

        st.info(
            "Enter one email per line. "
            "The application supports multiple batches of 100 emails."
        )

        emails_text = st.text_area(
            "Email Messages",
            placeholder=(
                "Congratulations! You have won a free iPhone.\n"
                "Please send me the project report.\n"
                "Claim your free reward now."
            ),
            height=250,
        )

        if st.button("🚀 Predict All Emails", key="manual_predict", type="primary"):

            emails = [
                line.strip()
                for line in emails_text.splitlines()
                if line.strip()
            ]

            if not emails:
                st.warning("Please enter at least one email.")

            else:
                with st.spinner("Processing emails..."):
                    results = process_emails_in_batches(emails)

                if results is not None:
                    show_batch_results(results)

    # --------------------------------------
    # TAB 2: CSV FILE UPLOAD
    # --------------------------------------

    with tab2:

        section("📁 Upload Email CSV File")

        st.info(
            "Upload a CSV file containing email messages. "
            "Select the column containing the email text."
        )

        uploaded_file = st.file_uploader(
            "Choose CSV File",
            type=["csv"],
            help="Upload a CSV file containing your email dataset.",
        )

        if uploaded_file is not None:

            try:
                # Read CSV file
                try:
                    uploaded_file.seek(0)
                    df = pd.read_csv(uploaded_file, encoding="utf-8-sig")
                except UnicodeDecodeError:
                    uploaded_file.seek(0)
                    df = pd.read_csv(uploaded_file, encoding="latin-1")

                if df.empty:
                    st.warning("The uploaded CSV file is empty.")

                else:
                    st.success(f"Successfully uploaded {len(df):,} rows.")

                    section("👀 CSV File Preview")

                    st.dataframe(
                        df.head(10),
                        use_container_width=True,
                        hide_index=True,
                    )

                    email_column = st.selectbox(
                        "Select Email Text Column",
                        options=df.columns.tolist(),
                    )

                    if st.button("🚀 Start CSV Prediction", key="csv_predict", type="primary"):

                        emails = df[email_column].dropna().astype(str).str.strip()
                        emails = emails[emails.str.len() > 0].tolist()

                        if not emails:
                            st.warning("No valid email messages found in this column.")

                        else:
                            with st.spinner("Classifying uploaded emails..."):
                                results = process_emails_in_batches(emails)

                            if results is not None:
                                show_batch_results(results)

            except Exception as e:
                st.error(f"Unable to read CSV file: {str(e)}")