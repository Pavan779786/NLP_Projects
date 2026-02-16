from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


review1 = "The movie was amazing with great acting and story"
review2 = "Excellent film with wonderful performances and storyline"


vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform([review1, review2])


similarity = cosine_similarity(vectors[0], vectors[1])

print("Movie Review Similarity Score:", similarity[0][0])
