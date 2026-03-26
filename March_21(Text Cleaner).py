import string

stopwords = ["is", "this", "i", "was", "it", "the"]

def clean_text(text):
    text = text.lower()  # lowercase
    text = text.translate(str.maketrans('', '', string.punctuation))  # remove punctuation
    
    words = text.split()
    words = [word for word in words if word not in stopwords]  # remove stopwords
    
    return " ".join(words)

# Test
sentence = "This is an AMAZING book!!!"
print(clean_text(sentence))