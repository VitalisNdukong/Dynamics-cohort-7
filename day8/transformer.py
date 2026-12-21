text = "the dog crossed the street because it was scared"
tokens = text.split()
print(tokens)
print(len(tokens))
embeddings = {
    "dog": [0.9, 0.1],
    "cat": [0.8, 0.2],
    "street": [0.1, 0.9],
}
print(embeddings["dog"])
def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]

print("dog-cat", dot(embeddings["dog"], embeddings["cat"]))
print("dog-street", dot(embeddings["dog"], embeddings["street"]))
attention = {"it": {"dog": 0.8, "street": 0.2}}
print(attention["it"])
context_limit = 9
print("fits:", len(tokens) <= context_limit)