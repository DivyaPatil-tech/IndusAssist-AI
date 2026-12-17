import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer

from backend.prompts.rag_prompt import create_rag_prompt
from backend.services.llm_service import generate_answer


# Project folder location
PROJECT_DIR = Path(__file__).resolve().parents[2]

# ChromaDB location
CHROMA_FOLDER = PROJECT_DIR / "data" / "chroma_db"

# Embedding model
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Load embedding model only once
embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)


def ask_indusassist(question):

    # Step 1: Convert question into embedding
    query_embedding = embedding_model.encode(question).tolist()

    # Step 2: Connect to ChromaDB
    client = chromadb.PersistentClient(
        path=str(CHROMA_FOLDER)
    )

    collection = client.get_collection(
        name="indusassist_manuals"
    )

    # Step 3: Retrieve relevant chunks

    # Detect whether the user requested the S120/S150 manual
    question_lower = question.lower()

    query_filter = None

    if "s120" in question_lower or "s150" in question_lower:
        query_filter = {
            "document_name": {
                "$eq": "Siemens_S120_S150 -_LH1_0112_eng.pdf"
            }
        }

    query_arguments = {
        "query_embeddings": [query_embedding],
        "n_results": 10,
        "include": ["documents", "metadatas", "distances"]
    }

    # Apply document-level filtering when a manual is specified
    if query_filter:
        query_arguments["where"] = query_filter

    results = collection.query(**query_arguments)



    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    # Keep only relevant chunks
    print("\n--- RETRIEVAL DIAGNOSTICS ---")

    for i, (document, metadata, distance) in enumerate(
        zip(documents, metadatas, distances)
    ):
        print(f"\nChunk {i + 1}")
        print(f"Distance: {distance:.4f}")
        print(f"Manual: {metadata.get('document_name', 'Unknown')}")
        print(f"Page: {metadata.get('page_number', 'Unknown')}")
        print("Content:")
        print(document)



    filtered_results = [
        (document, metadata)
        for document, metadata, distance
        in zip(documents, metadatas, distances)
        if distance <= 1.0
    ]

    documents = [item[0] for item in filtered_results]
    metadatas = [item[1] for item in filtered_results]


    if not documents:
        return {
            "answer": "No relevant information found in the uploaded manuals.",
            "sources": []
        }

    # # Step 4: Prepare context and remove exact duplicates
    context_parts = []
    sources = []

    seen_chunks = set()

    for document, metadata in zip(documents, metadatas):

        document_name = metadata.get("document_name", "Unknown")
        page_number = metadata.get("page_number", "Unknown")

        chunk_key = (
            document_name,
            page_number,
            document.strip()
        )

        if chunk_key in seen_chunks:
            continue

        seen_chunks.add(chunk_key)

        context_parts.append(
            f"Source: {document_name}, Page: {page_number}\n"
            f"{document}"
        )

        source = {
            "document": document_name,
            "page": page_number
        }

        if source not in sources:
            sources.append(source)

    retrieved_context = "\n\n".join(context_parts)

    print("\n--- CONTEXT SUMMARY ---")
    print("Retrieved chunks:", len(documents))
    print("Chunks after exact duplicate removal:", len(context_parts))


    print("\n---DUPLICATE REMOVAL SUMMARY---")
    print("Chunks after duplicate removal:",len(context_parts))


    # Step 5: Create RAG prompt
    prompt = create_rag_prompt(
        question,
        retrieved_context
    )

    # Step 6: Generate answer using Gemini
    answer = generate_answer(prompt)

    # Step 7: Return answer and sources
    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    user_question = input("Ask IndusAssist AI: ")

    result = ask_indusassist(user_question)

    print("\nIndusAssist AI Answer:\n")
    print(result["answer"])

    print("\nSources:\n")

    for source in result["sources"]:
        print(
            f'{source["document"]} - Page {source["page"]}'
        )

