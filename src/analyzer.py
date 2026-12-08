from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
def analyze_answer(answer, expected_keywords):

    # Convert the answer into lowercase
    answer = answer.lower()

    # Convert expected keywords into a list
    keywords = expected_keywords.lower().split(",")

    # Remove extra spaces
    keywords = [word.strip() for word in keywords]

    # Find keywords present in the answer
    found_keywords = []
    missing_keywords = []

    for keyword in keywords:
        if keyword in answer:
            found_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    # Calculate keyword coverage
    score = (len(found_keywords) / len(keywords)) * 100

    return {
        "score": round(score, 2),
        "found_keywords": found_keywords,
        "missing_keywords": missing_keywords
    }
    
def calculate_similarity(answer, expected_answer):

    if not answer.strip() or not expected_answer.strip():
        return 0.0

    documents = [
        answer.lower().strip(),
        expected_answer.lower().strip()
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    return round(float(similarity[0][0]) * 100, 2)

    documents = [answer, expected_answer]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    return round(float(similarity[0][0]) * 100, 2)

def analyze_full_answer(answer, expected_keywords, expected_answer):

    # 1. Keyword analysis
    keyword_result = analyze_answer(
        answer, expected_keywords
    )

    # 2. TF-IDF similarity
    similarity_score = calculate_similarity(
        answer, expected_answer
    )

    # 3. Semantic similarity
    semantic_score = calculate_semantic_similarity(
        answer, expected_answer
    )

    # 4. Combined score
    final_score = (
        keyword_result["score"] * 0.30
        + similarity_score * 0.20
        + semantic_score * 0.50
    )

    return {
        "keyword_score": keyword_result["score"],
        "similarity_score": similarity_score,
        "semantic_score": semantic_score,
        "final_score": round(final_score, 2),
        "found_keywords": keyword_result["found_keywords"],
        "missing_keywords": keyword_result["missing_keywords"]
    }
def calculate_semantic_similarity(answer, expected_answer):

    if not answer.strip() or not expected_answer.strip():
        return 0.0

    embeddings = model.encode([
        answer,
        expected_answer
    ])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )

    return round(float(similarity[0][0]) * 100, 2)