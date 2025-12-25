# 🧠 Resume Keyword Analyzer (ATS-Friendly Scanner) 

## 💡 Overview
The **Resume Keyword Analyzer** is an offline Python tool that compares a resume against a job description and shows how well the resume matches — similar to how an **ATS (Applicant Tracking System)** works.

It extracts important keywords from both texts, calculates a match score, and highlights missing skills so users can improve their resumes for better job opportunities.

---

## 🚀 Features

### 📄 Resume & Job Description Input
- Paste resume and job description text directly
- Works entirely offline

### 📊 ATS Match Score
- Calculates how closely the resume matches the job description
- Displays a percentage-based compatibility score

### 🧠 Keyword Analysis
- Identifies:
  - Matched keywords
  - Missing keywords
- Uses NLP-based TF-IDF vectorization

### 🎯 Skill Gap Detection
- Shows what important skills or terms are missing from the resume

---

## 🧠 Concepts & Technologies Used
- Python
- Natural Language Processing (NLP)
- TF-IDF vectorization
- Keyword extraction
- Text cleaning and preprocessing
- Cosine similarity logic

---

## 📦 Installation

### Install dependency:
```bash
pip install scikit-learn
