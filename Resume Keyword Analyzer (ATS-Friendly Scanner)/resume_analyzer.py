from sklearn.feature_extraction.text import TfidfVectorizer
import re

def clean(text):
    text = re.sub(r"[^a-zA-Z ]", " ", text.lower())
    return text

def main():
    print("🧠 Resume Keyword Analyzer \n")

    print("Paste Resume (press ENTER twice to finish):")
    resume = []
    while True:
        line = input()
        if line.strip() == "":
            break
        resume.append(line)
    resume_text = clean(" ".join(resume))

    print("\nPaste Job Description (press ENTER twice to finish):")
    jd = []
    while True:
        line = input()
        if line.strip() == "":
            break
        jd.append(line)
    jd_text = clean(" ".join(jd))

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform([resume_text, jd_text])

    features = vectorizer.get_feature_names_out()
    resume_vec = tfidf.toarray()[0]
    jd_vec = tfidf.toarray()[1]

    matched = []
    missing = []

    for i in range(len(features)):
        if jd_vec[i] > 0 and resume_vec[i] > 0:
            matched.append(features[i])
        elif jd_vec[i] > 0 and resume_vec[i] == 0:
            missing.append(features[i])

    match_percent = (len(matched) / max(1, len(matched) + len(missing))) * 100

    print("\n📊 ATS Match Report")
    print("-" * 40)
    print(f"Match Score: {match_percent:.2f}%")

    print("\n✅ Matched Keywords:")
    print(", ".join(matched[:20]))

    print("\n❌ Missing Keywords:")
    print(", ".join(missing[:20]))

if __name__ == "__main__":
    main()
