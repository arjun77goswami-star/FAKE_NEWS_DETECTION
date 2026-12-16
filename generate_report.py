import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_report_doc():
    doc = Document()
    
    # Page setup
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Palette
    COLOR_PRIMARY = RGBColor(99, 102, 241)     # Indigo #6366F1
    COLOR_DARK = RGBColor(15, 23, 42)          # Navy #0F172A
    COLOR_MUTED = RGBColor(100, 116, 139)      # Slate #64748B
    COLOR_SUCCESS = RGBColor(16, 185, 129)     # Emerald #10B981

    # Header Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("COLLEGE PROBLEM-BASED LEARNING (PBL) PROJECT REPORT\n")
    run.font.size = Pt(11)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY

    main_title = title.add_run("AI-Powered Fake News Detection & Credibility Analysis System\n")
    main_title.font.size = Pt(22)
    main_title.font.bold = True
    main_title.font.color.rgb = COLOR_DARK

    sub_title = title.add_run("Team Roles, Technical Workflow, Viva Guide & Future Roadmap (English + Hinglish)")
    sub_title.font.size = Pt(12)
    sub_title.font.color.rgb = COLOR_MUTED

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # ---------------------------------------------------------
    # SECTION 1: PROJECT SUMMARY (AASAN BHASHA ME)
    # ---------------------------------------------------------
    h1 = doc.add_heading("1. Project Overview & Working (Aasan Bhasha Me)", level=1)
    h1.paragraph_format.space_before = Pt(14)

    p = doc.add_paragraph()
    p.add_run("Simple English:\n").bold = True
    p.add_run(
        "This project is a Machine Learning web application that detects whether an entered news headline or article "
        "is 'Likely Real' or 'Likely Fake'. Instead of using hardcoded rules or keyword blacklists, it uses a real trained "
        "machine learning model (Naive Bayes, Logistic Regression, Random Forest, and SVM). It also provides Explainable AI "
        "by highlighting the top 5 keywords that influenced the prediction, along with a confidence percentage, and saves all "
        "records into a local SQLite database."
    )

    p_hinglish = doc.add_paragraph()
    p_hinglish.add_run("Hinglish (For Easy Understanding):\n").bold = True
    p_hinglish.add_run(
        "Ye project ek complete Machine Learning web app hai jo kisi bhi news ya headline ko check karke batata hai ki wo "
        "'Likely Real' hai ya 'Likely Fake'. Isme koi fake ya fixed rules nahi lagaye gaye hain, balki 4 alag-alag real ML models "
        "train kiye gaye hain. Model news ko scan karta hai, confidence percentage nikalta hai, aur saath me 5 aise main keywords "
        "bhi batata hai jinki wajah se ye decision liya gaya (Explainable AI). Saara data local SQLite database me save hota hai "
        "aur poora project bina internet ke 100% offline chalta hai."
    )

    # ---------------------------------------------------------
    # SECTION 2: TEAM WORK DIVISION (KAUN KYA EXPLAIN KAREGA)
    # ---------------------------------------------------------
    h2 = doc.add_heading("2. Team Work Breakdown (Teacher ke saamne kaun kya bolega)", level=1)
    h2.paragraph_format.space_before = Pt(16)

    doc.add_paragraph(
        "If the professor or external examiner asks: 'What was your individual contribution to this project?', "
        "each team member should explain their assigned module as described below:"
    )

    roles = [
        {
            "member": "Member 1: Team Leader",
            "title": "System Architecture, Flask Backend & Full-Stack Integration",
            "files": "app.py, run.bat, run.ps1, system design",
            "english": (
                "My primary contribution was designing the end-to-end system architecture and developing the Flask web backend. "
                "I created the REST API routing (/predict, /dashboard, /api/history), integrated the machine learning inference "
                "engine with the frontend, and managed cross-platform offline deployment using custom batch launchers (run.bat)."
            ),
            "hinglish": (
                "Mera kaam tha pura system architect karna aur Flask backend develop karna. Maine app.py me saare routes banaye, "
                "ML model ko frontend se connect kiya, aur run.bat script banayi taaki ye project kisi bhi computer par bina "
                "configuration ke 1-click me offline run ho sake."
            )
        },
        {
            "member": "Member 2: Arjun Nath Goswami (Roll No: 15)",
            "title": "Machine Learning Engineering, Model Comparison & Persistence",
            "files": "ml/train.py, ml/predict.py, models/metrics.json",
            "english": (
                "My responsibility was the core Machine Learning modeling. I trained and benchmarked 4 distinct algorithms: "
                "Multinomial Naive Bayes, Logistic Regression, Random Forest, and Support Vector Machine (SVM). I calculated "
                "Accuracy, Precision, Recall, and Weighted F1-Score for each model, serialized the champion model using joblib, "
                "and created the predict_news() inference pipeline."
            ),
            "hinglish": (
                "Mera main role Machine Learning training aur model comparison ka tha. Maine 4 alag-alag algorithms train kiye aur "
                "unka benchmark nikala (Accuracy, Precision, Recall, F1-Score). Hamara champion model Naive Bayes bana kyunki uska "
                "F1-score sabse balanced tha. Maine joblib use karke model save kiya aur predict.py banaya jo real-time prediction deta hai."
            )
        },
        {
            "member": "Member 3: Team Member",
            "title": "Natural Language Processing (NLP) & Feature Extraction",
            "files": "ml/preprocess.py, data/news.csv, data/nltk_data/",
            "english": (
                "I handled the text preprocessing and NLP feature extraction pipeline. News text is highly unstructured, so I created "
                "cleaning logic to strip URLs, HTML tags, and special characters using Regex, removed English stopwords using NLTK, "
                "and applied Porter Stemming. For feature extraction, I configured TF-IDF vectorization (unigrams + bigrams, 5000 max features) "
                "and strictly prevented data leakage by fitting only on the training set."
            ),
            "hinglish": (
                "Mera kaam NLP text preprocessing aur TF-IDF feature extraction ka tha. Raw news me bohot noise hoti hai, toh maine "
                "Regex se links aur special characters hataye, NLTK stopwords remove kiye, aur Porter Stemmer lagaya. Uske baad TF-IDF "
                "vectorizer se text ko numbers me convert kiya. Sabse important cheez ye dhyaan rakhi ki TF-IDF sirf training data pe "
                "fit ho taaki data leakage na ho."
            )
        },
        {
            "member": "Member 4: Team Member",
            "title": "Database Architecture, Explainable AI & Analytics Dashboard",
            "files": "database/db.py, templates/dashboard.html, static/chart.min.js",
            "english": (
                "My contribution was designing the SQLite database and building the Explainable AI (XAI) and Analytics module. "
                "I implemented SQLite persistence to track all predictions with timestamps. Furthermore, I developed the keyword "
                "attribution algorithm that extracts the top 5 influential words behind every prediction, and integrated local Chart.js "
                "for the Model Benchmark Dashboard."
            ),
            "hinglish": (
                "Mera role database design, Explainable AI aur Analytics Dashboard ka tha. Maine SQLite database banaya jisme har "
                "prediction ka text, result, confidence aur timestamp log hota hai. Saath hi, black-box AI ki jagah top 5 influential "
                "words extract kiye taaki user ko pata chale ki model ne ye faisla kyu liya, aur Dashboard pe performance graph banaya."
            )
        }
    ]

    for r in roles:
        box = doc.add_table(rows=4, cols=1)
        box.alignment = WD_TABLE_ALIGNMENT.CENTER
        box.autofit = False
        
        # Cell 0: Header
        c0 = box.cell(0, 0)
        c0.width = Inches(6.8)
        set_cell_background(c0, "1E293B")
        set_cell_margins(c0, top=120, bottom=120, left=180, right=180)
        p = c0.paragraphs[0]
        run1 = p.add_run(f"📌 {r['member']} — {r['title']}\n")
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = RGBColor(248, 250, 252)
        run2 = p.add_run(f"Key Files: {r['files']}")
        run2.font.size = Pt(9.5)
        run2.font.color.rgb = RGBColor(148, 163, 184)

        # Cell 1: English
        c1 = box.cell(1, 0)
        c1.width = Inches(6.8)
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c1, top=100, bottom=100, left=180, right=180)
        p = c1.paragraphs[0]
        p.add_run("What to say in English:\n").bold = True
        p.add_run(r['english'])

        # Cell 2: Hinglish
        c2 = box.cell(2, 0)
        c2.width = Inches(6.8)
        set_cell_background(c2, "F1F5F9")
        set_cell_margins(c2, top=100, bottom=100, left=180, right=180)
        p = c2.paragraphs[0]
        p.add_run("Hindi / Hinglish me samjhane ke liye:\n").bold = True
        p.add_run(r['hinglish'])

        # Empty spacer
        c3 = box.cell(3, 0)
        c3.width = Inches(6.8)
        set_cell_background(c3, "FFFFFF")
        c3.paragraphs[0].paragraph_format.space_after = Pt(8)

    # ---------------------------------------------------------
    # SECTION 3: STEP-BY-STEP WORKING FLOW
    # ---------------------------------------------------------
    h3 = doc.add_heading("3. Step-by-Step Technical Working Flow", level=1)
    h3.paragraph_format.space_before = Pt(14)

    steps = [
        ("Step 1: Input Ingestion", "User enters news text in the web form. Javascript validates non-empty input."),
        ("Step 2: NLP Preprocessing", "Text is lowercased, URLs/HTML tags/special characters are stripped, NLTK stopwords removed, and words reduced to roots via Porter Stemmer."),
        ("Step 3: TF-IDF Vectorization", "Cleaned text is transformed into a 5,000-dimensional TF-IDF vector using the pre-fitted training vocabulary."),
        ("Step 4: Machine Learning Inference", "The saved champion model (MultinomialNB) predicts probability scores for Class 0 (Real) and Class 1 (Fake)."),
        ("Step 5: Explainable AI (XAI)", "The system extracts the top 5 words having the highest feature weights for the predicted class."),
        ("Step 6: SQLite Logging & UI Display", "Verdict ('Likely Real' or 'Likely Fake'), confidence %, keywords, and timestamp are saved to SQLite and rendered on screen.")
    ]

    for st, desc in steps:
        p = doc.add_paragraph()
        p.add_run(f"✔ {st}: ").bold = True
        p.add_run(desc)

    # ---------------------------------------------------------
    # SECTION 4: TOP 10 VIVA / EXAM QUESTIONS & ANSWERS
    # ---------------------------------------------------------
    h4 = doc.add_heading("4. Top 10 Viva Questions with Ready Answers (Hinglish + English)", level=1)
    h4.paragraph_format.space_before = Pt(16)

    viva_qa = [
        {
            "q": "Q1. Why did you choose Naive Bayes as the best model?",
            "ans": (
                "English: Multinomial Naive Bayes is based on Bayes' Theorem and handles sparse high-dimensional text data exceptionally well. "
                "In our experiments, it achieved optimal Weighted F1-score with sub-millisecond inference speed and zero overfitting.\n"
                "Hinglish: Naive Bayes text classification ke liye bohot fast aur accurate hota hai. Iska mathematical assumption feature independence "
                "pe based hai jo high-dimensional TF-IDF vectors pe efficiently kaam karta hai."
            )
        },
        {
            "q": "Q2. What is TF-IDF and why did you use it instead of Bag of Words (CountVectorizer)?",
            "ans": (
                "English: Bag of Words only counts word frequency, so common words get high scores. TF-IDF balances Term Frequency with Inverse Document "
                "Frequency, penalizing ubiquitous words and boosting discriminative, sensationalist words.\n"
                "Hinglish: CountVectorizer sirf ginata hai ki shabd kitni baar aaya. TF-IDF un shabdon ko zyada importance deta hai jo rare aur "
                "informative hote hain, aur aam shabdon ko penalize karta hai."
            )
        },
        {
            "q": "Q3. What is Data Leakage and how did you prevent it?",
            "ans": (
                "English: Data leakage occurs if information from the test dataset leaks into model training. We strictly prevented it by fitting the "
                "TfidfVectorizer ONLY on the training split (X_train). Test data and user inputs are strictly transformed, never fitted.\n"
                "Hinglish: Data leakage tab hota hai agar model training ke dauran test data ki vocabulary dekh le. Humne TF-IDF ko sirf training set "
                "pe fit kiya aur test set pe sirf transform lagaya."
            )
        },
        {
            "q": "Q4. Why did you use F1-Score instead of only Accuracy?",
            "ans": (
                "English: Accuracy can be misleading if the dataset has class imbalance. F1-Score is the harmonic mean of Precision and Recall, "
                "ensuring that both False Positives (labeling real news as fake) and False Negatives (missing fake news) are equally penalized.\n"
                "Hinglish: Sirf accuracy se asli performance nahi pata chalti agar data me ek class zyada ho. F1-Score precision aur recall ka "
                "harmonic mean hota hai, jo zyada reliable metric hai."
            )
        },
        {
            "q": "Q5. Why do your predictions say 'Likely Real' instead of claiming 100% True?",
            "ans": (
                "English: This is an important Responsible AI principle. Machine Learning models detect statistical linguistic patterns in text, "
                "not absolute empirical ground reality. Stating 'Likely Real' or 'Likely Fake' provides decision support without claiming omniscience.\n"
                "Hinglish: AI pattern pe predict karta hai, bhagwan nahi hai. Isliye 'Likely Fake' bolna ethically sahi hai taaki user blindly trust na kare."
            )
        },
        {
            "q": "Q6. How does your Explainable AI (XAI) feature work?",
            "ans": (
                "English: In ml/predict.py, we inspect the model's feature log-probabilities (for Naive Bayes) or coefficients (for linear models), "
                "multiply them by the TF-IDF weight of words present in the user text, and rank the top 5 highest-weighted keywords.\n"
                "Hinglish: Hum input text ke har word ka TF-IDF weight model ke learned weight se multiply karte hain aur top 5 highest score wale words "
                "screen pe highlight karte hain."
            )
        },
        {
            "q": "Q7. Why did you choose SQLite instead of MongoDB or MySQL?",
            "ans": (
                "English: SQLite is serverless, zero-configuration, and self-contained in a single file (predictions.db). It enables 100% offline "
                "portability across any computer without requiring background database services.\n"
                "Hinglish: SQLite me koi alag server install nahi karna padta. Ek single file me sab save hota hai, jisse project pen-drive me daal ke "
                "kahi bhi chalaya ja sakta hai."
            )
        },
        {
            "q": "Q8. How did you make the project run 100% offline?",
            "ans": (
                "English: 1) Model & vectorizer are saved locally in models/ via joblib. 2) NLTK stopwords corpus is bundled in data/nltk_data/. "
                "3) Chart.js is hosted locally in static/chart.min.js. 4) SQLite is embedded locally.\n"
                "Hinglish: Saari cheezein (model, stopwords, charts, database) project folder ke andar hi store hain, isliye internet band hone par bhi "
                "sab smoothly chalta hai."
            )
        },
        {
            "q": "Q9. What are the 4 algorithms you compared in ml/train.py?",
            "ans": (
                "English: 1) Multinomial Naive Bayes, 2) Logistic Regression, 3) Random Forest Classifier, 4) Linear Support Vector Machine (SVM).\n"
                "Hinglish: Humne 4 algorithms compare kiye: Naive Bayes, Logistic Regression, Random Forest aur SVM."
            )
        },
        {
            "q": "Q10. How can this project be improved in future phases?",
            "ans": (
                "English: 1) Multimodal detection (detecting fake images/videos via CNN/ViT). 2) Transformer models like BERT/RoBERTa. "
                "3) Social media propagation graph analysis. 4) Chrome extension for real-time browsing verification.\n"
                "Hinglish: Aage chal kar hum isme images/video deepfakes check karna, BERT transformer models lagana, aur Chrome extension banana add kar sakte hain."
            )
        }
    ]

    for item in viva_qa:
        p = doc.add_paragraph()
        p.add_run(item['q'] + "\n").bold = True
        p.add_run(item['ans'])
        p.paragraph_format.space_after = Pt(10)

    # ---------------------------------------------------------
    # SECTION 5: FUTURE SCOPE
    # ---------------------------------------------------------
    h5 = doc.add_heading("5. Future Enhancements & Scope", level=1)
    h5.paragraph_format.space_before = Pt(14)

    enhancements = [
        ("1. Multimodal Deepfake Verification:", "Combine NLP with Computer Vision (ResNet / Vision Transformers) to verify accompanying photos and deepfake videos."),
        ("2. BERT & Transformer Architecture:", "Fine-tune pretrained transformers (BERT / RoBERTa) to capture deep contextual semantics and complex sarcastic nuances."),
        ("3. Social Media Graph Analysis:", "Analyze retweeting patterns and bot coordination using Graph Neural Networks (GNNs)."),
        ("4. Browser Extension Deployment:", "Package the model as a Chrome/Firefox extension that automatically checks tweets, Reddit posts, and news feeds in real time.")
    ]

    for title, desc in enhancements:
        p = doc.add_paragraph()
        p.add_run(f"🚀 {title} ").bold = True
        p.add_run(desc)

    # Save to project folder & Desktop
    project_doc_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Fake_News_Detection_Team_Report.docx")
    desktop_doc_path = os.path.join(os.path.expanduser("~"), "Desktop", "Fake_News_Detection_Team_Report.docx")
    
    doc.save(project_doc_path)
    print("Report doc saved to project:", project_doc_path)
    
    try:
        doc.save(desktop_doc_path)
        print("Report doc saved to Desktop:", desktop_doc_path)
    except Exception as e:
        print("Note: Could not save docx to Desktop:", e)

def create_plain_text_viva_guide():
    content = """================================================================================
   AI-POWERED FAKE NEWS DETECTION & CREDIBILITY ANALYSIS SYSTEM
   TEAM WORK DIVISION, PROJECT EXPLANATION & VIVA PREPARATION GUIDE
   (Specially Prepared for Arjun Nath Goswami & Team - 4 Members)
================================================================================

--------------------------------------------------------------------------------
PART 1: PROJECT WORKING IN SUPER SIMPLE WORDS (AASAN BHASHA ME)
--------------------------------------------------------------------------------
Simple English:
This project is an AI-powered web application where anyone can paste a news headline
or article. The system passes the text through an NLP pipeline, transforms it using
TF-IDF, and runs it through a real trained Machine Learning model to determine if it is:
-> "Likely Real" OR "Likely Fake"
It also provides Explainable AI (XAI) by showing the top 5 keywords that influenced
the decision, displays a confidence percentage, and logs everything in a local SQLite
database. The entire project runs 100% offline.

Hinglish:
Ye project ek real Machine Learning website hai jisme user koi bhi news headline ya
article paste karta hai. Hamara system text ko saaf karta hai (NLP), numbers me convert
karta hai (TF-IDF), aur hamara train kiya hua model predict karta hai ki news "Likely Real"
hai ya "Likely Fake". Saath hi ye 5 keywords bhi batata hai jinki wajah se ye result aaya
(Explainable AI), aur database me save karta hai. Poora project offline chalta hai.

--------------------------------------------------------------------------------
PART 2: WHO DID WHAT? (TEACHER KE SAAMNE KAUN KYA BOLEGA)
--------------------------------------------------------------------------------

MEMBER 1: TEAM LEADER (Full-Stack Integration & Architecture)
• Key Files: app.py, run.bat, run.ps1, system design
• English:
  "I was responsible for the overall system architecture and Flask backend development.
   I built the application routes (/predict, /dashboard, /api/history), integrated the
   machine learning prediction engine with the user interface, and created portable
   launch scripts (run.bat) so the project runs with 1-click on any Windows machine."
• Hinglish:
  "Mera kaam overall system design aur Flask backend ka tha. Maine app.py me routes banaye,
   frontend ko trained model aur database se connect kiya, aur run.bat script banayi taaki
   bina kisi software setup ke ye project 1-click me kisi bhi computer pe chal sake."

MEMBER 2: ARJUN NATH GOSWAMI - ROLL NO: 15 (Machine Learning & Evaluation)
• Key Files: ml/train.py, ml/predict.py, models/metrics.json
• English:
  "My contribution was core Machine Learning modeling. I trained and benchmarked 4 algorithms:
   Naive Bayes, Logistic Regression, Random Forest, and SVM. I evaluated them across Accuracy,
   Precision, Recall, and F1-Score. Naive Bayes gave the most balanced F1-score, so I
   serialized it with joblib and built the real-time predict_news() inference pipeline."
• Hinglish:
  "Mera main role Machine Learning training ka tha. Maine 4 alag-alag algorithms train kiye:
   Naive Bayes, Logistic Regression, Random Forest aur SVM. Inhe compare kiya aur best model
   (Naive Bayes) ko joblib se save kiya. Phir predict.py banaya jo input text ko test karke
   confidence score aur verdict nikalta hai."

MEMBER 3: TEAM MEMBER (NLP & Feature Engineering)
• Key Files: ml/preprocess.py, data/news.csv, data/nltk_data/
• English:
  "I developed the NLP preprocessing and TF-IDF feature extraction pipeline. I implemented
   regex cleaning to strip HTML tags, links, and special characters, removed English
   stopwords using NLTK, and applied Porter Stemming. For feature extraction, I configured
   TF-IDF with unigrams and bigrams, strictly fitting only on training data to prevent
   data leakage."
• Hinglish:
  "Mera kaam NLP text preprocessing aur TF-IDF feature extraction ka tha. News text bohot
   noisy hota hai, toh maine regex se links aur symbols hataye, stopwords remove kiye aur
   Porter Stemming lagayi. Uske baad TF-IDF vectorizer se text ko numbers me convert kiya,
   aur dhyan rakha ki TF-IDF sirf training data pe fit ho taaki data leakage na ho."

MEMBER 4: TEAM MEMBER (Database & Explainable AI / Analytics)
• Key Files: database/db.py, templates/dashboard.html, static/chart.min.js
• English:
  "My responsibility was the SQLite database architecture and the Explainable AI (XAI)
   module. I built the SQLite schema to log every prediction with timestamps. Additionally,
   I developed the keyword attribution algorithm that surfaces the top 5 words driving
   the prediction, and built the Analytics Dashboard using local Chart.js to visualize
   model performance."
• Hinglish:
  "Mera role database management aur Explainable AI ka tha. Maine SQLite database banaya
   jisme har user search ka record store hota hai. Saath hi, black-box AI ki jagah top 5
   keywords highlight kiye jisse user ko pata chale ki model ne ye faisla kyu liya, aur
   Analytics Dashboard par comparison charts visualize kiye."

--------------------------------------------------------------------------------
PART 3: TOP 10 VIVA QUESTIONS WITH DIRECT ANSWERS
--------------------------------------------------------------------------------
Q1: Why Naive Bayes over other models?
Ans: Naive Bayes text classification ke liye bohot tez aur accurate hota hai. Iska
     probabilistic approach sparse high-dimensional text vectors pe bina overfit huye
     sub-millisecond latency deta hai.

Q2: What is TF-IDF and why use it?
Ans: TF-IDF (Term Frequency - Inverse Document Frequency) aam shabdon (like 'the', 'is')
     ki importance kam karta hai aur rare/informative shabdon (like 'alien', 'fraud')
     ko high weight deta hai. CountVectorizer se ye bohot zyada smart hota hai.

Q3: What is Data Leakage and how did you prevent it?
Ans: Data leakage tab hota hai jab test data ki information training phase me leak ho jaye.
     Humne TfidfVectorizer ko SIRF training data (X_train) par fit kiya. Test data aur user
     input ko sirf transform kiya jata hai, fit nahi.

Q4: Why F1-Score instead of only Accuracy?
Ans: Agar dataset me class imbalance ho, toh Accuracy dhoka de sakti hai. F1-Score
     Precision aur Recall ka harmonic mean hota hai, jo False Positives aur False Negatives
     dono ko balance karta hai.

Q5: Why predict "Likely Fake" instead of 100% Fake?
Ans: Ye Responsible AI principle hai. ML model statistical patterns pe predict karta hai,
     absolute factual truth guarantee nahi karta. "Likely Fake" bolna technically aur
     ethically correct hai.

Q6: How does Explainable AI work in your project?
Ans: Hamare predict.py me model ke learned weights aur user ke text ke TF-IDF score ko
     multiply karke rank kiya jata hai, jisse top 5 sabse influential shabd nikalte hain.

Q7: Why SQLite?
Ans: SQLite serverless aur zero-configuration hai. Pura database ek single file me rehta
     hai (predictions.db), isliye project ko bina kisi setup ke kisi bhi PC pe chalaya
     ja sakta hai.

Q8: How does it run 100% offline?
Ans: Trained model files, NLTK stopwords, Chart.js library aur SQLite database sabhi
     project folder ke andar locally save hain. Internet ki zero requirement hai.

Q9: What were the 4 models compared?
Ans: 1. Multinomial Naive Bayes
     2. Logistic Regression
     3. Random Forest Classifier
     4. Support Vector Machine (SVM)

Q10: Future scope me kya improve kar sakte hain?
Ans: 1. Multimodal Fake News (Images aur Video Deepfakes check karna).
     2. Pretrained Transformers (BERT/RoBERTa) use karna.
     3. Chrome Extension banana real-time social media checking ke liye.
================================================================================
"""
    project_txt_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "TEAM_VIVA_PREPARATION_GUIDE.txt")
    desktop_txt_path = os.path.join(os.path.expanduser("~"), "Desktop", "TEAM_VIVA_PREPARATION_GUIDE.txt")
    
    with open(project_txt_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Viva guide txt saved to project:", project_txt_path)
    
    try:
        with open(desktop_txt_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Viva guide txt saved to Desktop:", desktop_txt_path)
    except Exception as e:
        print("Note: Could not save txt to Desktop:", e)

if __name__ == '__main__':
    create_report_doc()
    create_plain_text_viva_guide()
