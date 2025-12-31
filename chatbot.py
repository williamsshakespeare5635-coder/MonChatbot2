from utils import load_text_chunks, get_most_relevant_chunk

# Charger les chunks une seule fois
chunks = load_text_chunks("pg28233.txt")

def chatbot(query):
    response = get_most_relevant_chunk(query, chunks)
    return response

# Boucle console simple
if __name__ == "__main__":
    print("Mon Chatbot 📚\n")
    while True:
        user_input = input("Votre question: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Au revoir !")
            break
        answer = chatbot(user_input)
        print("\nRéponse:", answer, "\n")
