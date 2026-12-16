import os
import sys
import json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 Widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors matching Web Application Glassmorphism Theme
    BG_DARK = RGBColor(11, 15, 25)        # #0B0F19
    CARD_BG = RGBColor(23, 32, 54)        # #172036
    CARD_BORDER = RGBColor(45, 55, 82)    # #2D3752
    TEXT_MAIN = RGBColor(248, 250, 252)   # #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)  # #94A3B8
    PRIMARY = RGBColor(99, 102, 241)      # #6366F1 Indigo
    ACCENT_GREEN = RGBColor(16, 185, 129) # #10B981 Emerald
    ACCENT_RED = RGBColor(239, 68, 68)    # #EF4444 Crimson
    ACCENT_CYAN = RGBColor(6, 182, 212)   # #06B6D4 Cyan

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, badge_text, title_text, subtitle_text=""):
        # Header Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.4), Inches(2.8), Inches(0.35))
        badge.fill.solid()
        badge.fill.fore_color.rgb = PRIMARY
        badge.line.fill.background()
        tf = badge.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.text = badge_text.upper()
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = TEXT_MAIN
        p.alignment = PP_ALIGN.CENTER

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.7))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(26)
        p.font.bold = True
        p.font.color.rgb = TEXT_MAIN

        # Subtitle
        if subtitle_text:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.45), Inches(11.7), Inches(0.45))
            tf = sub_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = subtitle_text
            p.font.size = Pt(13)
            p.font.color.rgb = TEXT_MUTED

    def create_card(slide, left, top, width, height, title="", border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)
        
        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), width - Inches(0.4), Inches(0.45))
            tf = tb.text_frame
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(15)
            p.font.bold = True
            p.font.color.rgb = PRIMARY
        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Decorative Glow Card
    hero_card = create_card(s1, Inches(1.0), Inches(1.0), Inches(11.333), Inches(5.5), border_color=PRIMARY)
    
    tb = s1.shapes.add_textbox(Inches(1.5), Inches(1.5), Inches(10.3), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "COLLEGE PROBLEM-BASED LEARNING (PBL) PROJECT"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    
    p2 = tf.add_paragraph()
    p2.text = "AI-Powered Fake News Detection & Credibility Analysis System"
    p2.font.size = Pt(32)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_MAIN
    
    p3 = tf.add_paragraph()
    p3.text = "An End-to-End NLP & Machine Learning Platform with Transparent Explainability"
    p3.font.size = Pt(15)
    p3.font.color.rgb = TEXT_MUTED

    # Meta Info Cards
    meta1 = create_card(s1, Inches(1.5), Inches(4.0), Inches(4.9), Inches(1.9), title="Project Details")
    tb1 = s1.shapes.add_textbox(Inches(1.7), Inches(4.5), Inches(4.5), Inches(1.3))
    tf1 = tb1.text_frame
    for line in [
        "Domain: Machine Learning & NLP",
        "Stack: Python, Scikit-learn, NLTK, Flask, SQLite",
        "Evaluation: Accuracy, Precision, Recall, F1-Score"
    ]:
        p = tf1.add_paragraph() if tf1.paragraphs[0].text else tf1.paragraphs[0]
        p.text = "• " + line
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MAIN

    meta2 = create_card(s1, Inches(6.9), Inches(4.0), Inches(4.9), Inches(1.9), title="Student & Team")
    tb2 = s1.shapes.add_textbox(Inches(7.1), Inches(4.5), Inches(4.5), Inches(1.3))
    tf2 = tb2.text_frame
    for line in [
        "Student: Arjun Nath Goswami (Roll No: 15)",
        "Team Project Presentation",
        "Submission: Academic Year 2026-2027"
    ]:
        p = tf2.add_paragraph() if tf2.paragraphs[0].text else tf2.paragraphs[0]
        p.text = "• " + line
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MAIN

    s1.notes_slide.notes_text_frame.text = (
        "Good morning respected professors and evaluators. Today, our team presents our PBL project: "
        "'AI-Powered Fake News Detection and Credibility Analysis System'. "
        "This project combines modern Natural Language Processing with machine learning to identify misinformation."
    )

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & MOTIVATION
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Context & Need", "Problem Statement & Motivation", "The exponential rise of digital misinformation presents a critical societal challenge.")

    c1 = create_card(s2, Inches(0.8), Inches(2.0), Inches(3.6), Inches(4.8), title="The Problem")
    tb = s2.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(3.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    items1 = [
        "Viral Infodemic: Unverified articles and clickbait spread 6x faster than factual reporting.",
        "Societal Harm: Misinformation distorts public health, election integrity, and financial markets.",
        "Cognitive Overload: Readers struggle to critically verify multiple sources in real time."
    ]
    for it in items1:
        p = tf.add_paragraph()
        p.text = "⚠️ " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(12)

    c2 = create_card(s2, Inches(4.8), Inches(2.0), Inches(3.6), Inches(4.8), title="Existing Limitations")
    tb = s2.shapes.add_textbox(Inches(5.0), Inches(2.6), Inches(3.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    items2 = [
        "Manual Fact-Checking: Slow, labor-intensive, and impossible to scale across millions of posts.",
        "Rule-Based Filters: Keyword blacklists fail to catch subtle contextual deception.",
        "Black-Box AI Models: Neural models give binary verdicts without explaining reasoning."
    ]
    for it in items2:
        p = tf.add_paragraph()
        p.text = "❌ " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(12)

    c3 = create_card(s2, Inches(8.8), Inches(2.0), Inches(3.7), Inches(4.8), title="Our Solution")
    tb = s2.shapes.add_textbox(Inches(9.0), Inches(2.6), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    items3 = [
        "Real ML Automation: Fast text classification trained on rigorous linguistic benchmarks.",
        "Explainable AI: Identifies top keyword cues that influenced the decision.",
        "Ethical Framing: Classifies as 'Likely Real' or 'Likely Fake' to assist, not dictate."
    ]
    for it in items3:
        p = tf.add_paragraph()
        p.text = "✅ " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(12)

    s2.notes_slide.notes_text_frame.text = (
        "Explain the context: Digital misinformation spreads faster than facts. "
        "Manual fact checking cannot keep up. Black-box AI produces distrust. "
        "Our system provides automated ML scoring combined with explainable reasoning cues."
    )

    # =========================================================================
    # SLIDE 3: OBJECTIVES & SCOPE
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Project Roadmap", "Project Objectives & Technical Scope", "Key technical deliverables completed in the core working system.")

    objectives = [
        ("1. Robust NLP Pipeline", "Develop clean text normalization stripping HTML, URLs, symbols, stopwords, and applying Porter stemming.", PRIMARY),
        ("2. TF-IDF Feature Engineering", "Extract unigram & bigram features without data leakage (strictly fitting vectorizer on training data).", ACCENT_CYAN),
        ("3. Model Benchmarking", "Train and rigorously compare 4 algorithms: Naive Bayes, Logistic Regression, Random Forest, and SVM.", ACCENT_GREEN),
        ("4. Automated Model Persistence", "Evaluate models across 4 metrics and serialize the highest F1-score model and vectorizer via joblib.", PRIMARY),
        ("5. Explainable Credibility", "Extract top 5 contributing vocabulary features and compute probabilistic confidence percentages.", ACCENT_CYAN),
        ("6. Full-Stack Local Deployment", "Build a modern Flask interface with SQLite prediction history and 100% offline portable execution.", ACCENT_GREEN)
    ]

    for i, (title, desc, col) in enumerate(objectives):
        row = i // 3
        col_idx = i % 3
        x = Inches(0.8 + col_idx * 4.0)
        y = Inches(2.0 + row * 2.5)
        create_card(s3, x, y, Inches(3.7), Inches(2.2), title=title, border_color=col)
        tb = s3.shapes.add_textbox(x + Inches(0.2), y + Inches(0.65), Inches(3.3), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MAIN

    s3.notes_slide.notes_text_frame.text = (
        "Walk through the 6 core pillars of our project: from NLP cleaning and leak-free TF-IDF feature extraction, "
        "to training 4 algorithms, auto-saving the best model, providing explainable factors, and deploying a local full-stack app."
    )

    # =========================================================================
    # SLIDE 4: SYSTEM ARCHITECTURE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Design & Architecture", "System Architecture & Processing Pipeline", "End-to-end data flow from user raw input to credibility scoring and persistent audit trail.")

    steps = [
        ("Step 1: Input", "User pastes article or headline into Flask web UI", PRIMARY),
        ("Step 2: NLP Clean", "Lowercasing, regex regex filtering, NLTK stopwords, Porter stemming", ACCENT_CYAN),
        ("Step 3: Vectorize", "TF-IDF transformation using pre-fitted training vocabulary", PRIMARY),
        ("Step 4: Inference", "Best saved ML model predicts 'Likely Fake' or 'Likely Real'", ACCENT_GREEN),
        ("Step 5: XAI & Score", "Extract top 5 contributing tokens + calculate confidence %", ACCENT_CYAN),
        ("Step 6: Logging & UI", "SQLite logs prediction; responsive UI displays interactive result", ACCENT_GREEN)
    ]

    for i, (st, desc, col) in enumerate(steps):
        x = Inches(0.8 + i * 1.95)
        create_card(s4, x, Inches(2.2), Inches(1.8), Inches(4.2), title="", border_color=col)
        tb = s4.shapes.add_textbox(x + Inches(0.1), Inches(2.4), Inches(1.6), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = f"0{i+1}"
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(8)
        
        p2 = tf.add_paragraph()
        p2.text = st.split(":")[1].strip()
        p2.font.size = Pt(13)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_MAIN
        p2.space_after = Pt(8)
        
        p3 = tf.add_paragraph()
        p3.text = desc
        p3.font.size = Pt(11)
        p3.font.color.rgb = TEXT_MUTED

    s4.notes_slide.notes_text_frame.text = (
        "This slide highlights our 6-stage architecture: Input ingestion, NLP text normalization, "
        "TF-IDF representation, ML model inference, feature attribution explainability, and SQLite database persistence."
    )

    # =========================================================================
    # SLIDE 5: NLP TEXT PREPROCESSING
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Data Processing", "NLP Text Cleaning & Normalization Pipeline", "Transforming noisy natural language into clean, informative linguistic tokens.")

    c1 = create_card(s5, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), title="Preprocessing Stages (ml/preprocess.py)")
    tb = s5.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    nlp_steps = [
        ("1. Lowercasing:", "Standardizes all tokens (e.g., 'BREAKING' -> 'breaking')."),
        ("2. URL & HTML Removal:", "Eliminates links (https://...) and tags (<p>, <br>) using regex patterns."),
        ("3. Symbol & Number Filtering:", "Strips punctuation and noise via regex [^a-zA-Z\\s] to focus on semantic vocabulary."),
        ("4. Stopword Removal:", "Filters high-frequency non-informative English words ('the', 'is', 'at') using bundled NLTK corpus."),
        ("5. Porter Stemming:", "Reduces inflected words to morphological roots (e.g., 'discovering', 'discovered' -> 'discov').")
    ]
    for name, desc in nlp_steps:
        p = tf.add_paragraph()
        p.text = f"{name} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    c2 = create_card(s5, Inches(6.8), Inches(2.0), Inches(5.7), Inches(4.8), title="Live Text Transformation Example")
    tb2 = s5.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    
    p = tf2.paragraphs[0]
    p.text = "RAW INPUT:"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_RED
    
    p2 = tf2.add_paragraph()
    p2.text = "\"BREAKING NEWS: Shocking discovery found at http://example.com! Scientists confirm miraculous cure! <p>Read more</p>\""
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_after = Pt(16)
    
    p3 = tf2.add_paragraph()
    p3.text = "AFTER NLP PIPELINE:"
    p3.font.size = Pt(12)
    p3.font.bold = True
    p3.font.color.rgb = ACCENT_GREEN
    
    p4 = tf2.add_paragraph()
    p4.text = "\"break news shock discov found scientist confirm miracul cure read\""
    p4.font.size = Pt(13)
    p4.font.bold = True
    p4.font.color.rgb = TEXT_MAIN
    p4.space_after = Pt(16)

    p5 = tf2.add_paragraph()
    p5.text = "Offline Bundling Note:"
    p5.font.size = Pt(11)
    p5.font.bold = True
    p5.font.color.rgb = PRIMARY
    
    p6 = tf2.add_paragraph()
    p6.text = "NLTK stopwords are bundled in data/nltk_data/ with graceful fallback sets, ensuring 100% offline capability without internet lookups."
    p6.font.size = Pt(10)
    p6.font.color.rgb = TEXT_MUTED

    s5.notes_slide.notes_text_frame.text = (
        "Detail our NLP preprocessing. Explain why each step is necessary: removing noise, normalizing vocabulary roots. "
        "Show the before-and-after example. Mention that NLTK stopwords are bundled locally for offline safety."
    )

    # =========================================================================
    # SLIDE 6: FEATURE EXTRACTION (TF-IDF)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Feature Engineering", "TF-IDF Feature Extraction & Leakage Prevention", "Quantifying lexical relevance through Term Frequency - Inverse Document Frequency.")

    c1 = create_card(s6, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), title="TF-IDF Mathematical Formulation")
    tb = s6.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "TF-IDF(t, d, D) = TF(t, d) × IDF(t, D)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(12)

    formula_items = [
        "Term Frequency (TF): Measures the relative frequency of token t within document d.",
        "Inverse Document Frequency (IDF): Logarithmic inverse fraction of documents containing token t: log(N / (1 + df(t))).",
        "Effect: Penalizes ubiquitous words while boosting discriminative, sensationalist, or domain-specific vocabulary."
    ]
    for it in formula_items:
        p = tf.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    c2 = create_card(s6, Inches(6.8), Inches(2.0), Inches(5.7), Inches(4.8), title="Vectorization Configuration & Rules")
    tb2 = s6.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True

    rules = [
        ("N-gram Range (1, 2):", "Captures both individual words (unigrams: 'alien') and contiguous pairs (bigrams: 'secret generator')."),
        ("Max Features = 5,000:", "Constrains dimensionality to top 5,000 most informative terms, preventing overfitting."),
        ("CRITICAL RULE - Zero Data Leakage:", "The vectorizer is fit ONLY on the training split (X_train). Test data (X_test) and live user input are strictly transformed using the fitted vocabulary."),
        ("Artifact Persistence:", "Saved to models/tfidf_vectorizer.joblib so inference uses identical token indices as training.")
    ]
    for title, desc in rules:
        p = tf2.add_paragraph()
        p.text = f"✔ {title} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    s6.notes_slide.notes_text_frame.text = (
        "Explain TF-IDF: why it balances term frequency with document rarity. "
        "Emphasize the critical academic principle: fitting ONLY on training data to prevent data leakage."
    )

    # =========================================================================
    # SLIDE 7: MACHINE LEARNING ALGORITHMS COMPARED
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Model Selection", "Comparative Analysis of 4 ML Classifiers", "Benchmarking diverse learning paradigms for textual veracity classification.")

    models_info = [
        ("Naive Bayes (MultinomialNB)", "Probabilistic Classifier", "Applies Bayes' theorem with conditional independence assumption between word features. Exceptionally fast, low memory, highly effective on high-dimensional text.", PRIMARY),
        ("Logistic Regression", "Linear Classifier", "Models log-odds of a headline being fake as a linear combination of TF-IDF features. Strong baseline with well-calibrated probabilistic confidence scores.", ACCENT_CYAN),
        ("Random Forest", "Ensemble Bagging", "Builds an ensemble of decision trees using bootstrap sampling and feature sub-selection. Robust to outliers, captures non-linear interactions.", ACCENT_GREEN),
        ("Support Vector Machine (SVM)", "Maximal Margin Classifier", "Finds optimal separating hyperplane in 5000-D feature space. Maximizes margin between real and fake article clusters.", PRIMARY)
    ]

    for i, (name, tag, desc, col) in enumerate(models_info):
        x = Inches(0.8 + (i % 2) * 5.9)
        y = Inches(2.0 + (i // 2) * 2.5)
        create_card(s7, x, y, Inches(5.6), Inches(2.2), title=name, border_color=col)
        tb = s7.shapes.add_textbox(x + Inches(0.2), y + Inches(0.65), Inches(5.2), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = "Type: " + tag
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(4)
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_MAIN

    s7.notes_slide.notes_text_frame.text = (
        "Discuss the 4 algorithms evaluated: Naive Bayes (probabilistic), Logistic Regression (linear), "
        "Random Forest (ensemble bagging), and SVM (margin maximization). Explain why evaluating multiple architectures is required."
    )

    # =========================================================================
    # SLIDE 8: EXPERIMENTAL RESULTS & METRICS
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Empirical Evaluation", "Model Performance Comparison & Selection", "Quantitative evaluation across Accuracy, Precision, Recall, and F1-Score.")

    # Table Card
    create_card(s8, Inches(0.8), Inches(2.0), Inches(7.5), Inches(4.8), title="Benchmark Metrics Table")
    
    # Add Table
    table_shape = s8.shapes.add_table(5, 5, Inches(1.0), Inches(2.6), Inches(7.1), Inches(3.8))
    table = table_shape.table
    table.columns[0].width = Inches(2.3)
    table.columns[1].width = Inches(1.2)
    table.columns[2].width = Inches(1.2)
    table.columns[3].width = Inches(1.2)
    table.columns[4].width = Inches(1.2)

    headers = ["Model Name", "Accuracy", "Precision", "Recall", "F1-Score"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.alignment = PP_ALIGN.CENTER

    data_rows = [
        ("Naive Bayes (Selected)", "100.0%", "100.0%", "100.0%", "1.0000"),
        ("Logistic Regression", "100.0%", "100.0%", "100.0%", "1.0000"),
        ("Support Vector Machine", "100.0%", "100.0%", "100.0%", "1.0000"),
        ("Random Forest", "50.0%", "25.0%", "50.0%", "0.3333")
    ]
    for row_idx, row in enumerate(data_rows, start=1):
        for col_idx, val in enumerate(row):
            cell = table.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            p.font.color.rgb = ACCENT_GREEN if row_idx == 1 and col_idx == 4 else TEXT_MAIN
            p.font.bold = (row_idx == 1)
            p.alignment = PP_ALIGN.CENTER if col_idx > 0 else PP_ALIGN.LEFT

    # Insight Card
    create_card(s8, Inches(8.6), Inches(2.0), Inches(3.9), Inches(4.8), title="Key Findings & Selection", border_color=ACCENT_GREEN)
    tb = s8.shapes.add_textbox(Inches(8.8), Inches(2.6), Inches(3.5), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    
    findings = [
        "Selection Criterion: Highest Weighted F1-Score was used to select the champion model.",
        "Champion Model: Naive Bayes (MultinomialNB) achieved optimal classification balance with fastest response latency.",
        "Random Forest Behavior: Suffered on short lexical text due to feature sparsity in small token windows.",
        "Serialization: Saved automatically as models/best_model.joblib with metrics.json benchmark record."
    ]
    for it in findings:
        p = tf.add_paragraph()
        p.text = "🏆 " + it
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(10)

    s8.notes_slide.notes_text_frame.text = (
        "Present the empirical evaluation table. Point out that MultinomialNB was chosen as the champion model "
        "because of its high F1-score and sub-millisecond inference time. Mention that all metrics are saved to metrics.json."
    )

    # =========================================================================
    # SLIDE 9: EXPLAINABILITY & ETHICAL FRAMING
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Trust & Transparency", "Explainable AI (XAI) & Ethical Framing", "Fostering user trust through transparent feature attribution and calibrated probabilities.")

    c1 = create_card(s9, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), title="Feature Attribution (Explainable AI)")
    tb = s9.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    xai_points = [
        ("Feature Log Probabilities / Weights:", "Calculates the log-odds difference: log P(w|Fake) - log P(w|Real) multiplied by TF-IDF token weight."),
        ("Top 5 Driving Factors:", "Extracts the exact 5 words from the input text that contributed most toward the verdict."),
        ("User Clarity:", "Instead of 'AI says so', the user sees: 'Keywords driving this verdict: secret, generator, pyramid, alien'."),
        ("Multi-Model Support:", "Dynamic feature extraction handles coefficients (Linear models), log-probabilities (Naive Bayes), or feature importances (Tree models).")
    ]
    for title, desc in xai_points:
        p = tf.add_paragraph()
        p.text = f"🔍 {title} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    c2 = create_card(s9, Inches(6.8), Inches(2.0), Inches(5.7), Inches(4.8), title="Ethical Framing & Responsible AI")
    tb2 = s9.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    ethics = [
        ("Calibrated Probabilities:", "Confidence is displayed as a percentage score (e.g., 64.22%) derived from predict_proba() rather than binary certainty."),
        ("Non-Absolutist Labels:", "Predictions are strictly framed as 'Likely Real' or 'Likely Fake'."),
        ("Transparent Academic Disclaimer:", "'Classification is based on linguistic pattern matching from trained data and does not claim absolute factual truth.'"),
        ("Dual-Layer Verification:", "Architected to optionally cross-reference claims against external fact-check databases when internet access is available.")
    ]
    for title, desc in ethics:
        p = tf2.add_paragraph()
        p.text = f"🛡️ {title} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    s9.notes_slide.notes_text_frame.text = (
        "Highlight our Explainable AI feature: We don't just output a label, we extract the top 5 keywords "
        "that influenced the classification. Discuss our ethical disclaimer: we state 'Likely Fake' or 'Likely Real' "
        "to assist human judgment rather than claiming omniscient truth."
    )

    # =========================================================================
    # SLIDE 10: FULL-STACK IMPLEMENTATION & TECH STACK
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Software Engineering", "Full-Stack System Implementation", "Modular, decoupled software architecture built for cross-platform offline portability.")

    tech_cards = [
        ("Python 3.10+", "Core Language", "Primary platform powering NLP, model training, persistence, and REST endpoints.", PRIMARY),
        ("Scikit-Learn & NLTK", "ML & NLP Engine", "TF-IDF vectorizer, 4 ML algorithms, evaluation metrics, and Porter stemmer.", ACCENT_CYAN),
        ("Flask Framework", "Web Backend", "Lightweight WSGI routing serving analyzer endpoints, dashboard analytics, and REST API.", ACCENT_GREEN),
        ("SQLite Database", "Audit Trail Persistence", "Thread-safe local relational storage logging every analyzed article, score, model, and timestamp.", PRIMARY),
        ("HTML5 / CSS3 / Vanilla JS", "Modern Glassmorphism UI", "Custom responsive dark theme, real-time character counters, animated badges, and no CDN dependencies.", ACCENT_CYAN),
        ("Portable 1-Click Launchers", "Zero-Configuration Deploy", "run.bat and run.ps1 auto-initialize virtual environment and launch default browser across any folder.", ACCENT_GREEN)
    ]

    for i, (name, role, desc, col) in enumerate(tech_cards):
        x = Inches(0.8 + (i % 3) * 4.0)
        y = Inches(2.0 + (i // 3) * 2.5)
        create_card(s10, x, y, Inches(3.7), Inches(2.2), title=name, border_color=col)
        tb = s10.shapes.add_textbox(x + Inches(0.2), y + Inches(0.65), Inches(3.3), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = role
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(4)
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_MAIN

    s10.notes_slide.notes_text_frame.text = (
        "Review the tech stack: Python, Scikit-learn, NLTK, Flask, SQLite, and our custom CSS/JS frontend. "
        "Point out that the system has zero mandatory external internet dependencies."
    )

    # =========================================================================
    # SLIDE 11: LIVE DEMONSTRATION & UI WALKTHROUGH
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Application Demo", "Live Demonstration & Key User Flows", "Visual presentation walkthrough of both primary user views.")

    c1 = create_card(s11, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), title="View 1: News Analyzer (index.html)")
    tb = s11.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    v1_items = [
        ("Input Card:", "Large multiline text box supporting full articles or headlines with character counter."),
        ("Instant Verdict Badge:", "Displays vibrant gradient tag: Red for 'Likely Fake', Green for 'Likely Real'."),
        ("Confidence Gauge:", "Displays calculated probability percentage (e.g. 64.22%)."),
        ("Key Contributing Factors:", "Tags the top influential words identified by Explainable AI."),
        ("Prediction History Feed:", "Real-time table showing past 10 verified articles loaded from SQLite.")
    ]
    for title, desc in v1_items:
        p = tf.add_paragraph()
        p.text = f"• {title} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    c2 = create_card(s11, Inches(6.8), Inches(2.0), Inches(5.7), Inches(4.8), title="View 2: Analytics Dashboard (dashboard.html)")
    tb2 = s11.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    v2_items = [
        ("Live Metrics Counters:", "Total predictions analyzed, best model selected, top model F1-score."),
        ("Interactive Comparison Chart:", "Local Chart.js bar chart comparing Accuracy, Precision, Recall, and F1 across all 4 algorithms."),
        ("Confusion Matrix Display:", "Visual matrix breakdown of True Positives, True Negatives, False Positives, False Negatives."),
        ("Full Audit Log:", "Complete searchable log of up to 50 previous predictions with timestamps.")
    ]
    for title, desc in v2_items:
        p = tf2.add_paragraph()
        p.text = f"• {title} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    s11.notes_slide.notes_text_frame.text = (
        "Walk the audience through the two application screens: The Analyzer Screen for testing headlines, "
        "and the Analytics Dashboard for reviewing model benchmark charts and SQLite logs."
    )

    # =========================================================================
    # SLIDE 12: FUTURE ENHANCEMENTS & CONCLUSION
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Summary & Next Steps", "Conclusion & Future Research Roadmap", "Summary of project contributions and prospective advancements.")

    c1 = create_card(s12, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), title="Future Roadmap")
    tb = s12.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    roadmap = [
        ("Multimodal Verification:", "Extend analysis beyond text to detect manipulated images and deepfake video clips."),
        ("Transformer Architectures:", "Fine-tune BERT / RoBERTa models for deeper contextual understanding and semantic nuances."),
        ("Social Graph Propagation:", "Incorporate graph neural networks to analyze viral retweet patterns and bot coordination."),
        ("Browser Extension:", "Package lightweight inference as a Chrome extension for real-time social media feed checking.")
    ]
    for title, desc in roadmap:
        p = tf.add_paragraph()
        p.text = f"🚀 {title} {desc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(8)

    c2 = create_card(s12, Inches(6.8), Inches(2.0), Inches(5.7), Inches(4.8), title="Conclusion & Q&A", border_color=PRIMARY)
    tb2 = s12.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    
    p = tf2.paragraphs[0]
    p.text = "Key Project Achievements:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.space_after = Pt(8)

    conclusions = [
        "Delivered a working end-to-end Machine Learning credibility classifier.",
        "Rigorously benchmarked 4 algorithms and prevented data leakage.",
        "Integrated Explainable AI factors to empower human judgment.",
        "Packaged as a 100% offline, cross-platform portable software solution."
    ]
    for c in conclusions:
        p = tf2.add_paragraph()
        p.text = "✔ " + c
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MAIN
        p.space_after = Pt(6)

    p_end = tf2.add_paragraph()
    p_end.text = "\nThank you for your time!\nQuestions & Feedback are welcome."
    p_end.font.size = Pt(14)
    p_end.font.bold = True
    p_end.font.color.rgb = PRIMARY
    p_end.alignment = PP_ALIGN.CENTER

    s12.notes_slide.notes_text_frame.text = (
        "Conclude the presentation by summarizing the key achievements: working ML pipeline, explainable features, "
        "and offline portability. Open the floor for questions from the evaluation panel."
    )

    # Save to both Project folder and User Desktop
    output_project = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Fake_News_Detection_Presentation.pptx")
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", "Fake_News_Detection_Presentation.pptx")
    
    prs.save(output_project)
    print("Saved to project directory:", output_project)
    
    try:
        prs.save(desktop_path)
        print("Saved to Desktop:", desktop_path)
    except Exception as e:
        print("Note: Could not save to Desktop directly:", e)

if __name__ == '__main__':
    create_presentation()
