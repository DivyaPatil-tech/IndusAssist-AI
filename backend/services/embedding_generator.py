import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Processed data folder
PROCESSED_FOLDER = PROJECT_DIR / "data" / "processed"

# Pretrained embedding model
MODEL_NAME = "all-MiniLM-L6-v2"


def generate_embeddings(chunk_file=None):

    chunk_files = (
        [chunk_file] if chunk_file else list(PROCESSED_FOLDER.glob("*_chunks.json")))

    if not chunk_files:
        print("No chunk files found.")
        return

    # Load pretrained transformer model
    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    for chunk_file in chunk_files:

        with open(chunk_file, "r", encoding="utf-8") as file:
            chunks = json.load(file)

        # Extract text from chunks
        texts = [chunk["text"] for chunk in chunks]

        print("Generating embeddings...")

        embeddings = model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=True
        )

        # Save embeddings
        output_file = PROCESSED_FOLDER / f"{chunk_file.stem}_embeddings.npy"

        np.save(output_file, embeddings)

        print("\nEmbeddings generated successfully!")
        print("Total chunks:", len(chunks))
        print("Embedding shape:", embeddings.shape)
        print("Saved location:", output_file)


if __name__ == "__main__":
    generate_embeddings()
