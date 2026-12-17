import json
import numpy as np
import chromadb
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Processed data folder
PROCESSED_FOLDER = PROJECT_DIR / "data" / "processed"

# ChromaDB persistent storage
CHROMA_FOLDER = PROJECT_DIR / "data" / "chroma_db"


def store_embeddings(chunk_file=None):

    chunk_files = (
        [chunk_file] if chunk_file else list(PROCESSED_FOLDER.glob("*_chunks.json")))

    if not chunk_files:
        print("No chunk files found.")
        return

    # Connect to persistent ChromaDB
    client = chromadb.PersistentClient(
        path=str(CHROMA_FOLDER)
    )

    # Create or access collection
    collection = client.get_or_create_collection(
        name="indusassist_manuals"
    )

    for chunk_file in chunk_files:

        embedding_file = PROCESSED_FOLDER / (
            f"{chunk_file.stem}_embeddings.npy"
        )

        if not embedding_file.exists():
            print("Embedding file not found:", embedding_file.name)
            continue

        with open(chunk_file, "r", encoding="utf-8") as file:
            chunks = json.load(file)

        embeddings = np.load(embedding_file)

        # Prepare ChromaDB records
        ids = [
            f"{chunk_file.stem}_{i}"
            for i in range(len(chunks))
        ]

        documents = [chunk["text"] for chunk in chunks]

        metadatas = [
            {
                "document_name": chunk["document_name"],
                "page_number": chunk["page_number"]
            }
            for chunk in chunks
        ]

       # Remove old records belonging to this document
        if chunks:
            collection.delete(
                where={
                    "document_name": {
                        "$eq": chunks[0]["document_name"]
                    }
                }
            )

        # Store updated records in ChromaDB in batches
        batch_size = 500

        for i in range(0, len(ids), batch_size):
            collection.upsert(
                ids=ids[i:i + batch_size],
                documents=documents[i:i + batch_size],
                embeddings=embeddings[i:i + batch_size].tolist(),
                metadatas=metadatas[i:i + batch_size]
            )

            print(f"Stored {min(i + batch_size, len(ids))} / {len(ids)} chunks")



        print("\nDocuments stored successfully!")
        print("Total chunks stored:", len(chunks))

    print("\nTotal records in ChromaDB:", collection.count())


if __name__ == "__main__":
    store_embeddings()
