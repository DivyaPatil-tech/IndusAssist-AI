import json
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# JSON file location
PROCESSED_FOLDER = PROJECT_DIR / "data" / "processed"


def create_text_chunks(json_file=None):

    json_files = (
        [json_file]
        if json_file
        else [
        file for file in PROCESSED_FOLDER.glob("*.json")
        if not file.stem.endswith("_chunks")
    ])

    if not json_files:
        print("No JSON files found.")
        return

    # Configure text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    for json_file in json_files:

        with open(json_file, "r", encoding="utf-8") as file:
            document_data = json.load(file)

        chunks = []

        for page in document_data["pages"]:

            page_chunks = text_splitter.split_text(page["text"])

            for chunk in page_chunks:
                if len(chunk.strip())<100:
                    continue
                chunks.append({
                    "document_name": document_data["document_name"],
                    "page_number": page["page_number"],
                    "text": chunk
                })

        print("\nDocument:", json_file.name)
        print("Total chunks created:", len(chunks))

        # Save chunks into JSON file
        output_file = PROCESSED_FOLDER / f"{json_file.stem}_chunks.json"

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(chunks, file, indent=4, ensure_ascii=False)

        print("Chunks saved successfully!")
        print("Saved location:", output_file)


if __name__ == "__main__":
    create_text_chunks()
