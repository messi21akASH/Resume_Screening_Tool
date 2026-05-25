import re
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords")

stop_words = set(stopwords.words("english"))

skills_list = [
    "python", "java", "c++", "c", "sql", "mysql", "mongodb",
    "machine learning", "deep learning", "nlp", "data science",
    "data analysis", "pandas", "numpy", "scikit-learn",
    "tensorflow", "keras", "pytorch", "html", "css",
    "javascript", "react", "node.js", "django", "flask",
    "streamlit", "excel", "power bi", "tableau", "git",
    "github", "communication", "leadership", "problem solving"
]


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9+#. ]", " ", text)
    text = re.sub(r"\s+", " ", text)

    words = text.split()
    words = [word for word in words if word not in stop_words]

    return " ".join(words)


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))