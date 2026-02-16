from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

resume_vector = np.array([[0.91, 0.84, 0.12, 0.07]])
job_vector    = np.array([[0.08, 0.10, 0.88, 0.92]])

score = cosine_similarity(resume_vector, job_vector)

print("Similarity Score:", score[0][0])
