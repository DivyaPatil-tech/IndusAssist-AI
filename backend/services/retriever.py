import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# ChromaDB storage location
CHROMA_FOLDER = PROJECT_DIR / "data" / "chroma_db"

# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"


def retrieve_relevant_chunks(question):

    # Load pretrained embedding model
    model = SentenceTransformer(MODEL_NAME)

    # Convert user question into embedding
    query_embedding = model.encode(question).tolist()

    # Connect to ChromaDB
    client = chromadb.PersistentClient(
        path=str(CHROMA_FOLDER)
    )

    # Access existing collection
    collection = client.get_collection(
        name="indusassist_manuals"
    )

    # Search for relevant chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    print("\nSimilarity Distances:")

    for distance in results["distances"][0]:
        print(distance)

    print("\nUser Question:", question)
    print("\nRelevant Information:\n")

    for i in range(len(results["documents"][0])):

        print(f"\nResult {i + 1}")

        print("Document:", results["metadatas"][0][i]["document_name"])

        print("Page Number:", results["metadatas"][0][i]["page_number"])

        print("Text:", results["documents"][0][i])

        print("--------------------------------")


if __name__ == "__main__":

    user_question = "Why is my induction motor overheating?"

    retrieve_relevant_chunks(user_question)
