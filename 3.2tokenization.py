from nltk.tokenize import word_tokenize


text="hello everyone "

a=word_tokenize(text)

print(a)

print("Number of tokens :" ,a)

print("Number of tokens",len(a))







from transformers import AutoTokenizer

a=AutoTokenizer.from_pretrained("bert-base-uncased")

text="HELLO WELCOME TO THE CLASS "

b=a.tokenize(text)

c=a.convert_tokens_to_ids(b)

print(a)
print(b)
print(c)