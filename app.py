from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# ── Career Data ────────────────────────────────────────────────────────────────

CAREER_PATHS = {
    "data_scientist": {
        "title": "Data Scientist",
        "icon": "🔬",
        "avg_salary": "$120,000",
        "demand": "Very High",
        "duration": "6–12 months",
        "description": "Analyse complex data to uncover insights and drive business decisions using ML and statistics.",
        "skills": ["Python", "Machine Learning", "Statistics", "SQL", "Data Visualisation", "TensorFlow", "Pandas", "NumPy"],
        "roadmap": [
            {"phase": "Foundation", "duration": "1–2 months", "topics": ["Python basics", "Statistics & Probability", "Linear Algebra", "SQL fundamentals"], "color": "#6366f1"},
            {"phase": "Core Skills", "duration": "2–3 months", "topics": ["Pandas & NumPy", "Data Visualisation", "EDA", "Feature Engineering"], "color": "#8b5cf6"},
            {"phase": "Machine Learning", "duration": "2–3 months", "topics": ["Supervised Learning", "Unsupervised Learning", "Model Evaluation", "Scikit-Learn"], "color": "#a855f7"},
            {"phase": "Advanced Topics", "duration": "2–3 months", "topics": ["Deep Learning", "NLP", "Computer Vision", "MLOps"], "color": "#c084fc"},
            {"phase": "Portfolio & Jobs", "duration": "1–2 months", "topics": ["Kaggle Projects", "GitHub Portfolio", "Interview Prep", "Networking"], "color": "#e879f9"},
        ],
        "resources": [
            {"name": "Fast.ai Deep Learning", "type": "Course", "url": "https://fast.ai", "free": True},
            {"name": "Kaggle Learn", "type": "Platform", "url": "https://kaggle.com/learn", "free": True},
            {"name": "Hands-On ML (Géron)", "type": "Book", "url": "#", "free": False},
        ]
    },
    "ml_engineer": {
        "title": "ML Engineer",
        "icon": "⚙️",
        "avg_salary": "$140,000",
        "demand": "Very High",
        "duration": "8–14 months",
        "description": "Build and deploy scalable ML systems in production environments with robust engineering practices.",
        "skills": ["Python", "PyTorch/TensorFlow", "Docker", "Kubernetes", "MLOps", "Cloud (AWS/GCP)", "CI/CD", "System Design"],
        "roadmap": [
            {"phase": "Software Engineering", "duration": "2–3 months", "topics": ["Python advanced", "Data Structures", "OOP", "Git & Linux"], "color": "#0ea5e9"},
            {"phase": "ML Fundamentals", "duration": "2–3 months", "topics": ["ML algorithms", "Deep Learning", "PyTorch", "Model Training"], "color": "#38bdf8"},
            {"phase": "MLOps & Infrastructure", "duration": "2–3 months", "topics": ["Docker", "Kubernetes", "CI/CD pipelines", "Model Serving"], "color": "#7dd3fc"},
            {"phase": "Cloud & Scale", "duration": "2–3 months", "topics": ["AWS SageMaker", "GCP Vertex AI", "Data Pipelines", "Monitoring"], "color": "#bae6fd"},
            {"phase": "Production Projects", "duration": "1–2 months", "topics": ["End-to-end systems", "Performance tuning", "Case studies", "Interviews"], "color": "#e0f2fe"},
        ],
        "resources": [
            {"name": "Full Stack Deep Learning", "type": "Course", "url": "https://fullstackdeeplearning.com", "free": True},
            {"name": "MLOps Zoomcamp", "type": "Course", "url": "https://github.com/DataTalksClub/mlops-zoomcamp", "free": True},
            {"name": "Designing ML Systems", "type": "Book", "url": "#", "free": False},
        ]
    },
    "ai_researcher": {
        "title": "AI Researcher",
        "icon": "🧠",
        "avg_salary": "$160,000",
        "demand": "High",
        "duration": "12–24 months",
        "description": "Push the boundaries of AI by developing novel algorithms, models, and theoretical frameworks.",
        "skills": ["Python", "PyTorch", "Mathematics", "Research Writing", "Transformers", "Reinforcement Learning", "LaTeX", "C++"],
        "roadmap": [
            {"phase": "Mathematics", "duration": "3–4 months", "topics": ["Advanced Linear Algebra", "Calculus & Optimisation", "Probability Theory", "Information Theory"], "color": "#10b981"},
            {"phase": "Deep Learning Theory", "duration": "3–4 months", "topics": ["Neural Networks", "Backpropagation", "Transformers", "Attention Mechanisms"], "color": "#34d399"},
            {"phase": "Research Skills", "duration": "2–3 months", "topics": ["Paper Reading", "Experiment Design", "Academic Writing", "Reproducibility"], "color": "#6ee7b7"},
            {"phase": "Specialisation", "duration": "3–6 months", "topics": ["NLP / Vision / RL", "SOTA models", "Novel contributions", "Benchmarks"], "color": "#a7f3d0"},
            {"phase": "Publication & Academia", "duration": "2–4 months", "topics": ["arXiv preprints", "Conference submissions", "Lab connections", "PhD applications"], "color": "#d1fae5"},
        ],
        "resources": [
            {"name": "Andrej Karpathy's Neural Nets", "type": "Video", "url": "https://karpathy.ai", "free": True},
            {"name": "Papers With Code", "type": "Platform", "url": "https://paperswithcode.com", "free": True},
            {"name": "Deep Learning (Goodfellow)", "type": "Book", "url": "https://deeplearningbook.org", "free": True},
        ]
    },
    "nlp_engineer": {
        "title": "NLP Engineer",
        "icon": "💬",
        "avg_salary": "$130,000",
        "demand": "Very High",
        "duration": "6–10 months",
        "description": "Build systems that understand, generate, and process human language — from chatbots to search engines.",
        "skills": ["Python", "Transformers", "HuggingFace", "BERT/GPT", "SpaCy", "NLTK", "LangChain", "Vector DBs"],
        "roadmap": [
            {"phase": "NLP Basics", "duration": "1–2 months", "topics": ["Text preprocessing", "Tokenisation", "Regular expressions", "NLTK/SpaCy"], "color": "#f59e0b"},
            {"phase": "Classical NLP", "duration": "1–2 months", "topics": ["TF-IDF", "Word Embeddings", "Word2Vec", "Topic Modelling"], "color": "#fbbf24"},
            {"phase": "Modern Transformers", "duration": "2–3 months", "topics": ["Attention mechanism", "BERT & variants", "GPT models", "HuggingFace"], "color": "#fcd34d"},
            {"phase": "LLM Applications", "duration": "2–3 months", "topics": ["Fine-tuning", "RAG systems", "LangChain", "Vector databases"], "color": "#fde68a"},
            {"phase": "Production NLP", "duration": "1–2 months", "topics": ["API deployment", "Evaluation metrics", "A/B testing", "Monitoring"], "color": "#fef3c7"},
        ],
        "resources": [
            {"name": "HuggingFace Course", "type": "Course", "url": "https://huggingface.co/course", "free": True},
            {"name": "Stanford CS224N", "type": "Course", "url": "https://web.stanford.edu/class/cs224n/", "free": True},
            {"name": "Natural Language Processing with Transformers", "type": "Book", "url": "#", "free": False},
        ]
    },
    "cv_engineer": {
        "title": "Computer Vision Engineer",
        "icon": "👁️",
        "avg_salary": "$135,000",
        "demand": "High",
        "duration": "7–12 months",
        "description": "Develop systems that understand and interpret visual information — from image recognition to autonomous vehicles.",
        "skills": ["Python", "OpenCV", "PyTorch", "CNNs", "Object Detection", "Image Segmentation", "CUDA", "C++"],
        "roadmap": [
            {"phase": "Image Fundamentals", "duration": "1–2 months", "topics": ["Image processing", "OpenCV basics", "Colour spaces", "Filters"], "color": "#ef4444"},
            {"phase": "Deep Learning for Vision", "duration": "2–3 months", "topics": ["CNNs", "ResNet/VGG", "Transfer Learning", "PyTorch"], "color": "#f87171"},
            {"phase": "Object Detection", "duration": "2–3 months", "topics": ["YOLO", "Faster R-CNN", "Anchor boxes", "mAP metrics"], "color": "#fca5a5"},
            {"phase": "Advanced Vision", "duration": "2–3 months", "topics": ["Segmentation", "GANs", "NeRF", "Vision Transformers"], "color": "#fecaca"},
            {"phase": "Deployment", "duration": "1–2 months", "topics": ["TensorRT", "ONNX", "Edge devices", "Real-time systems"], "color": "#fee2e2"},
        ],
        "resources": [
            {"name": "CS231n Stanford", "type": "Course", "url": "http://cs231n.stanford.edu", "free": True},
            {"name": "PyTorch Vision Tutorials", "type": "Docs", "url": "https://pytorch.org/tutorials/", "free": True},
            {"name": "Programming Computer Vision (Solem)", "type": "Book", "url": "#", "free": False},
        ]
    },
    "data_engineer": {
        "title": "Data Engineer",
        "icon": "🏗️",
        "avg_salary": "$115,000",
        "demand": "Very High",
        "duration": "6–10 months",
        "description": "Design and build pipelines that collect, store, and transform data at scale for analytics and ML.",
        "skills": ["Python", "SQL", "Apache Spark", "Airflow", "dbt", "Kafka", "Cloud Storage", "Data Warehousing"],
        "roadmap": [
            {"phase": "Data Foundations", "duration": "1–2 months", "topics": ["Advanced SQL", "Database design", "Python for data", "Shell scripting"], "color": "#14b8a6"},
            {"phase": "Pipeline Tools", "duration": "2–3 months", "topics": ["Apache Airflow", "dbt", "ETL patterns", "Data quality"], "color": "#2dd4bf"},
            {"phase": "Big Data", "duration": "2–3 months", "topics": ["Apache Spark", "Kafka streaming", "Hadoop ecosystem", "Distributed computing"], "color": "#5eead4"},
            {"phase": "Cloud Platforms", "duration": "2–3 months", "topics": ["BigQuery", "Snowflake", "Redshift", "Data lakes"], "color": "#99f6e4"},
            {"phase": "Architecture", "duration": "1–2 months", "topics": ["Data mesh", "Lakehouse pattern", "Cost optimisation", "Interviews"], "color": "#ccfbf1"},
        ],
        "resources": [
            {"name": "Data Engineering Zoomcamp", "type": "Course", "url": "https://github.com/DataTalksClub/data-engineering-zoomcamp", "free": True},
            {"name": "Fundamentals of Data Engineering", "type": "Book", "url": "#", "free": False},
            {"name": "dbt Learn", "type": "Platform", "url": "https://courses.getdbt.com", "free": True},
        ]
    },
}

QUIZ_QUESTIONS = [
    {
        "id": 1,
        "question": "What excites you most about working with data?",
        "options": [
            {"text": "Finding hidden patterns and telling stories with data", "scores": {"data_scientist": 3, "ai_researcher": 1}},
            {"text": "Building robust systems that process data at scale", "scores": {"ml_engineer": 2, "data_engineer": 3}},
            {"text": "Creating AI that understands human language", "scores": {"nlp_engineer": 3, "ai_researcher": 2}},
            {"text": "Making machines see and understand the visual world", "scores": {"cv_engineer": 3, "ml_engineer": 1}},
        ]
    },
    {
        "id": 2,
        "question": "Which best describes your current background?",
        "options": [
            {"text": "Mathematics / Statistics degree or strong quantitative background", "scores": {"data_scientist": 2, "ai_researcher": 3}},
            {"text": "Software engineering or computer science background", "scores": {"ml_engineer": 3, "data_engineer": 2}},
            {"text": "Linguistics, humanities, or communication background", "scores": {"nlp_engineer": 3}},
            {"text": "Photography, art, robotics or visual domains", "scores": {"cv_engineer": 3}},
        ]
    },
    {
        "id": 3,
        "question": "Where do you want to work in 3 years?",
        "options": [
            {"text": "Top research lab (OpenAI, DeepMind, Google Brain)", "scores": {"ai_researcher": 3, "ml_engineer": 1}},
            {"text": "Fast-growing tech startup as a founding team member", "scores": {"ml_engineer": 2, "nlp_engineer": 2, "data_scientist": 1}},
            {"text": "Large enterprise solving real-world business problems", "scores": {"data_scientist": 3, "data_engineer": 2}},
            {"text": "Autonomous vehicles, robotics or hardware companies", "scores": {"cv_engineer": 3, "ml_engineer": 2}},
        ]
    },
    {
        "id": 4,
        "question": "Which project sounds most exciting to you?",
        "options": [
            {"text": "Building a chatbot that can have natural conversations", "scores": {"nlp_engineer": 3, "ai_researcher": 1}},
            {"text": "Designing a system that detects objects in real-time video", "scores": {"cv_engineer": 3, "ml_engineer": 1}},
            {"text": "Creating a recommendation engine for millions of users", "scores": {"ml_engineer": 2, "data_scientist": 2, "data_engineer": 1}},
            {"text": "Architecting a data lake for a Fortune 500 company", "scores": {"data_engineer": 3}},
        ]
    },
    {
        "id": 5,
        "question": "How do you feel about mathematics and theory?",
        "options": [
            {"text": "I love deep theory — proofs and derivations are fun", "scores": {"ai_researcher": 3, "data_scientist": 1}},
            {"text": "I appreciate it, but prefer applying it to real problems", "scores": {"data_scientist": 2, "ml_engineer": 2, "nlp_engineer": 1}},
            {"text": "I prefer practical engineering over heavy theory", "scores": {"ml_engineer": 2, "data_engineer": 3, "cv_engineer": 1}},
            {"text": "I want just enough math to get the job done", "scores": {"data_engineer": 2, "nlp_engineer": 2}},
        ]
    },
]

# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/careers")
def get_careers():
    summary = {}
    for key, val in CAREER_PATHS.items():
        summary[key] = {
            "title": val["title"],
            "icon": val["icon"],
            "avg_salary": val["avg_salary"],
            "demand": val["demand"],
            "duration": val["duration"],
            "description": val["description"],
            "skills": val["skills"],
        }
    return jsonify(summary)

@app.route("/api/career/<career_id>")
def get_career(career_id):
    if career_id not in CAREER_PATHS:
        return jsonify({"error": "Career not found"}), 404
    return jsonify(CAREER_PATHS[career_id])

@app.route("/api/quiz")
def get_quiz():
    return jsonify(QUIZ_QUESTIONS)

@app.route("/api/quiz/result", methods=["POST"])
def quiz_result():
    data = request.get_json()
    answers = data.get("answers", [])

    scores = {k: 0 for k in CAREER_PATHS}

    for answer in answers:
        q_id = answer.get("question_id")
        opt_idx = answer.get("option_index")
        if q_id is None or opt_idx is None:
            continue
        question = next((q for q in QUIZ_QUESTIONS if q["id"] == q_id), None)
        if not question or opt_idx >= len(question["options"]):
            continue
        for career, pts in question["options"][opt_idx]["scores"].items():
            if career in scores:
                scores[career] += pts

    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_careers = []
    for career_id, score in sorted_scores[:3]:
        c = CAREER_PATHS[career_id]
        top_careers.append({
            "id": career_id,
            "title": c["title"],
            "icon": c["icon"],
            "avg_salary": c["avg_salary"],
            "demand": c["demand"],
            "duration": c["duration"],
            "description": c["description"],
            "score": score,
            "match_pct": min(int((score / 15) * 100), 99),
        })

    return jsonify({"results": top_careers})

@app.route("/api/roadmap/<career_id>")
def get_roadmap(career_id):
    if career_id not in CAREER_PATHS:
        return jsonify({"error": "Not found"}), 404
    career = CAREER_PATHS[career_id]
    return jsonify({
        "title": career["title"],
        "icon": career["icon"],
        "roadmap": career["roadmap"],
        "resources": career["resources"],
        "skills": career["skills"],
    })

@app.route("/api/stats")
def get_stats():
    return jsonify({
        "total_careers": len(CAREER_PATHS),
        "avg_salary_range": "$115K – $160K",
        "job_growth": "38% by 2030",
        "learners": "50,000+",
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)