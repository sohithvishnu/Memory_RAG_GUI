from langchain_ollama import OllamaEmbeddings


OLLAMA_MODEL = "llama3.2"
embed = OllamaEmbeddings(model=OLLAMA_MODEL)
input_text = "This is the conversation summary"

vector = embed.embed_query(input_text)

print(vector)