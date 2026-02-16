
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity



student_skills = "Python Java SQL"
internship_requirements = "Python SQL Machine Learning"

vectors = vectorizer.fit_transform([student_skills, internship_requirements])


similarity = cosine_similarity(vectors[0], vectors[1])

print("Skills Match Similarity:", similarity[0][0])
