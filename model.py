# =============================================================
# model.py — The "Brain" of the Resume Analyzer
# =============================================================
# What this file does:
#   - Takes two pieces of text (a resume and a job description)
#   - Converts them into numbers using TF-IDF
#   - Measures how similar they are using Cosine Similarity
#   - Returns a score between 0% and 100%
#
# Key concepts:
#   TF-IDF  → Gives importance scores to each word
#   Cosine  → Measures the angle between two word-vectors
#             (0° = identical, 90° = nothing in common)
# =============================================================

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def get_similarity_score(resume_text: str, job_description: str) -> float:
    """
    Compare a resume against a job description.

    Parameters:
        resume_text     : Plain text extracted from the resume
        job_description : Plain text of the job posting

    Returns:
        A float between 0.0 and 100.0 representing the match percentage.
    """

    # Step 1 ─ Bundle both texts into a list.
    #           TfidfVectorizer always needs a collection (corpus) of documents.
    documents = [resume_text, job_description]

    # Step 2 ─ Create the TF-IDF vectorizer.
    #   stop_words="english" removes common words like "the", "is", "and"
    #   that carry no real meaning.
    vectorizer = TfidfVectorizer(stop_words="english")

    # Step 3 ─ Fit & transform: learn the vocabulary, then convert each
    #           document into a vector of TF-IDF weights.
    #   Result shape: (2 documents  ×  N unique words)
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Step 4 ─ Compute cosine similarity between the two vectors.
    #   cosine_similarity returns a 2×2 matrix; [0][1] is the score
    #   between document-0 (resume) and document-1 (job description).
    score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])

    # Step 5 ─ Convert to a percentage rounded to 2 decimal places.
    percentage = round(float(score[0][0]) * 100, 2)

    return percentage
