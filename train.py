from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import joblib


def main():
    skills = [
        "python machine learning data analysis",
        "html css javascript react",
        "network security ethical hacking",
        "python deep learning tensorflow",
        "java spring backend api",
        "sql excel data visualization"
    ]

    career = [
        "Data Scientist",
        "Web Developer",
        "Cybersecurity",
        "AI Engineer",
        "Backend Developer",
        "Data Analyst"
    ]

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(skills)
    y = career

    model = RandomForestClassifier(random_state=42)
    model.fit(X, y)

    joblib.dump(model, "model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")

    print("Model and vectorizer saved to model.pkl and vectorizer.pkl")


if __name__ == "__main__":
    main()
