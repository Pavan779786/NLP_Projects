'''
Term Frequency - Inverse Document Frequency 

Used to find out how important a word in a sentence or document
'''





# from sklearn.feature_extraction.text import TfidfVectorizer


# sentences=[
#     "Apple is a fruit",
#     "Apple is a company"
#     ]

# a=TfidfVectorizer()
# b=a.fit_transform(sentences)

# print(b.toarray())






from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


sentence=[
    "apple is a fruit",
    "apple is a company"
]

a=TfidfVectorizer()

b=a.fit_transform(sentence)

c=cosine_similarity(b[0],b[1])

print(c)

