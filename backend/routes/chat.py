
from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from pathlib import Path

from backend.services.rag_pipeline import ask_indusassist
from backend.services.pdf_reader import extract_pdf_text
from backend.services.text_chunker import create_text_chunks
from backend.services.embedding_generator import generate_embeddings
from backend.services.vector_store import store_embeddings

router = APIRouter()


# Request format
class ChatRequest(BaseModel):
    question: str


# API endpoint
@router.post("/ask")
def ask_question(request: ChatRequest):

    try:
        if not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty."
            )

        result = ask_indusassist(request.question)

        return {
            "success": True,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Something went wrong: {str(e)}"
        )

@router.get("/manuals")
def get_uploaded_manuals():

    project_dir = Path(__file__).resolve().parents[2]
    manuals_folder = project_dir / "data" / "manuals"

    manuals_folder.mkdir(parents=True, exist_ok=True)

    pdf_files = sorted(manuals_folder.glob("*.pdf"))

    return {
        "success": True,
        "total_manuals": len(pdf_files),
        "manuals": [
            {
                "filename": pdf.name
            }
            for pdf in pdf_files
        ]
    }

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    project_dir = Path(__file__).resolve().parents[2]
    manuals_folder = project_dir / "data" / "manuals"

    manuals_folder.mkdir(parents=True, exist_ok=True)

    filename = Path(file.filename).name
    file_path = manuals_folder / filename

    if file_path.exists():
        raise HTTPException(
            status_code=409,
            detail="A file with this name already exists."
        )

    contents = await file.read()
    file_path.write_bytes(contents)

    # Step 1: Extract PDF text
    extract_pdf_text(file_path)

    # Step 2: Create text chunks
    json_file = project_dir / "data" / "processed" / f"{file_path.stem}.json"
    create_text_chunks(json_file)

    # Step 3: Generate embeddings
    chunk_file = project_dir / "data" / "processed" / f"{file_path.stem}_chunks.json"
    generate_embeddings(chunk_file)

    # Step 4: Store embeddings in ChromaDB
    store_embeddings(chunk_file)

    return {
        "success": True,
        "message": "PDF uploaded and processed successfully.",
        "filename": filename
    }

