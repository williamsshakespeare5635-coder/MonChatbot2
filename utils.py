import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Prétraitement
def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s\.]', '', text)  # garder les points pour découpage
    return text

# Charger le texte et découper en phrases
def load_text_chunks(filename):
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    text = preprocess(text)
    # découper par points et filtrer les phrases vides
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    # on limite chaque chunk à ~2-3 phrases pour éviter les réponses trop longues
    chunks = []
    temp_chunk = ""
    for s in sentences:
        if len(temp_chunk.split()) + len(s.split()) <= 50:  # max 50 mots par chunk
            temp_chunk += " " + s
        else:
            chunks.append(temp_chunk.strip())
            temp_chunk = s
    if temp_chunk:
        chunks.append(temp_chunk.strip())
    return chunks

# Trouver le chunk le plus pertinent
def get_most_relevant_chunk(query, chunks):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(chunks + [query])
    sim = cosine_similarity(vectors[-1], vectors[:-1])
    index = sim.argmax()
    return chunks[index]

