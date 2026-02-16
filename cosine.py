from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity

# pip install scikit_learn


m1="python java"
m2="python html"


a = TfidfVectorizer()
b = a.fit_transform([m1,m2])

output = cosine_similarity(b[0],b[1])

print("Similarity score:", output)   


''''

need to compare two sentences that is 

Many vectors in A is compared to many vectors in B

Two compare Sentence1 with Sentences 2 matrix is required 



         B1
         
    A1  0.56      ---------->  (one row , one column)




'''