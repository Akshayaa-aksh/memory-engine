from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Store user texts
user_docs = {}

vectorizer = TfidfVectorizer()


def add_to_semantic(user_id, text):
    if user_id not in user_docs:
        user_docs[user_id] = []
    
    user_docs[user_id].append(text)


def search_semantic(user_id, query):
    if user_id not in user_docs or len(user_docs[user_id]) == 0:
        return []
    
    docs = user_docs[user_id]
    
    # Fit and transform
    vectors = vectorizer.fit_transform(docs + [query])
    
    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    
    scores = similarity[0]
    
    # Get top 2 similar
    top_indices = scores.argsort()[-2:][::-1]
    
    return [docs[i] for i in top_indices]