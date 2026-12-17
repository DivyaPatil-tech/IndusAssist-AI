from pathlib import Path
from pypdf import PdfReader
import json

# Find the project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# PDF storage location
PDF_FOLDER = PROJECT_DIR / "data" / "manuals"

PROCESSED_FOLDER = PROJECT_DIR / "data" / "processed"


def extract_pdf_text(pdf_file=None):

    pdf_files = [pdf_file] if pdf_file else list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        print("No PDF documents found.")
        return

    for pdf_file in pdf_files:

        print("\n================================")
        print("Document:", pdf_file.name)
        print("================================")

        try:
            reader = PdfReader(str(pdf_file))

            extracted_text = []

            print("Total pages:", len(reader.pages))

            for page_number, page in enumerate(reader.pages, start=1):

                text = page.extract_text() or ""

                if text.strip():
                    extracted_text.append({
                        "page_number":page_number,
                        "text":text
                    })

                print(f"\n--- Page {page_number} ---")
                print(text[:2000] if text.strip() else
                      "No extractable text found on this page.")

            # Prepare extracted content in JSON format
            document_data = {
                "document_name": pdf_file.name,
                "total_pages": len(reader.pages),
                "pages": extracted_text
            }

            # Create processed folder if it does not exist
            PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

            # Create JSON output file
            output_file = PROCESSED_FOLDER / f"{pdf_file.stem}.json"

            # Save data into JSON file
            with open(output_file, "w", encoding="utf-8") as json_file:
                json.dump(document_data, json_file, indent=4, ensure_ascii=False)

            print("\nJSON file saved successfully!")
            print("Saved location:", output_file)


        except Exception as error:
            print("Error reading PDF:", error)


if __name__ == "__main__":
    extract_pdf_text()

