IndusAssist AI

AI-Powered Industrial Equipment Troubleshooting & Maintenance Assistant

📌 Project Overview

IndusAssist AI is an AI-powered industrial equipment troubleshooting and maintenance assistant developed using Generative AI and Retrieval-Augmented Generation (RAG).

The application allows users to upload industrial equipment manuals in PDF format and ask questions about equipment operation, maintenance, faults and troubleshooting.

It retrieves relevant information from the uploaded technical manuals using semantic search and generates context-based answers using the Google Gemini API.

The main objective is to make searching and understanding complex industrial equipment documentation easier and faster.

🖥️ Application Preview

"IndusAssist AI Frontend" (docs/indusassist-interface.png)

IndusAssist AI application interface showing uploaded industrial manuals, troubleshooting questions and AI-generated responses.

✨ Key Features

- Upload industrial equipment manuals in PDF format.
- Extract text from uploaded PDF documents.
- Split extracted text into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store document embeddings in ChromaDB.
- Perform semantic search to retrieve relevant information.
- Generate context-based answers using Google Gemini API.
- Support manual-specific questions.
- Display source manual names and page references.
- Remove exact duplicate and highly similar retrieved chunks.
- Separate troubleshooting information by manual.
- Provide a web-based interface for interacting with the AI assistant.

🛠️ Technologies Used

Technology| Purpose
Python 3.11| Main programming language
FastAPI| Backend API development
HTML| Frontend structure
CSS| Frontend styling
JavaScript| Frontend functionality
ChromaDB| Vector database
Sentence Transformers| Text embedding generation
all-MiniLM-L6-v2| Embedding model
Google Gemini API| LLM-based answer generation
LangChain Text Splitters| Text chunking
PDF processing library| PDF text extraction

🧠 RAG Architecture and Workflow

IndusAssist AI uses a Retrieval-Augmented Generation (RAG) pipeline.

Document Processing Pipeline

1. PDF Upload: User uploads an industrial equipment manual.
2. Text Extraction: Text is extracted from the PDF document.
3. Text Chunking: Extracted text is divided into smaller chunks.
4. Embedding Generation: Sentence Transformers converts text chunks into numerical vectors.
5. Vector Storage: Embeddings and document metadata are stored in ChromaDB.

Question Answering Pipeline

1. User Query: User enters an industrial troubleshooting question.
2. Query Embedding: The question is converted into an embedding.
3. Semantic Retrieval: ChromaDB retrieves relevant document chunks.
4. Similarity Filtering: Retrieved information is filtered to improve relevance.
5. Duplicate Removal: Exact duplicate and highly similar chunks are removed.
6. Context Preparation: Relevant manual content is prepared as context.
7. Prompt Engineering: The question and retrieved context are passed to the RAG prompt.
8. LLM Response Generation: Google Gemini generates an answer using the retrieved context.
9. Source References: The application displays the source manual names and page numbers.

🔄 Project Architecture

                USER
                  |
                  v
          Frontend Interface
           (HTML, CSS, JS)
                  |
                  v
             FastAPI
                  |
          -----------------
          | |
          v v
      PDF Upload User Query
          | |
          v v
    PDF Text Query Embedding
    Extraction |
          | v
          v ChromaDB
     Text Chunking Semantic Search
          | |
          v v
   Embedding Model Relevant Chunks
          | |
          v v
       ChromaDB <---- Context Preparation
                           |
                           v
                      RAG Prompt
                           |
                           v
                     Gemini API
                           |
                           v
                    AI-Generated Answer
                           |
                           v
                   Answer + Sources
                           |
                           v
                    Frontend Display

📂 Project Structure

IndusAssist-AI/
│
├── backend/
│ ├── main.py
│ ├── prompts/
│ │ └── rag_prompt.py
│ ├── routes/
│ └── services/
│ ├── embedding_generator.py
│ ├── llm_service.py
│ ├── pdf_reader.py
│ ├── rag_pipeline.py
│ ├── text_chunker.py
│ └── vector_store.py
│
├── frontend/
│ ├── index.html
│ ├── style.css
│ └── script.js
│
├── data/
│ ├── manuals/
│ ├── processed/
│ └── chroma_db/
│
├── README.md
└── .gitignore

Note: This is the documented logical structure. Adjust individual filenames or folders if your final local project structure differs.

⚙️ Installation and Setup

Prerequisites

- Python 3.11
- Visual Studio Code
- Git
- Google Gemini API key

Step 1: Clone the Repository

git clone https://github.com/YOUR_GITHUB_USERNAME/IndusAssist-AI.git

Navigate to the project directory:

cd IndusAssist-AI

Replace "YOUR_GITHUB_USERNAME" with your actual GitHub username.

Step 2: Create a Virtual Environment

python -m venv venv

Activate the environment on Windows:

venv\Scripts\activate

Step 3: Install Dependencies

If the project contains a "requirements.txt" file:

pip install -r requirements.txt

Step 4: Configure Gemini API

Configure your Google Gemini API key using the environment variable expected by your backend code.

Keep API keys private. Never upload API keys or secret configuration files to GitHub.

Step 5: Run the Application

From the main project directory, execute:

uvicorn backend.main:app --reload

Step 6: Open the Application

Open the following URL in your browser:

http://127.0.0.1:8000/app/

💡 Example Questions

Users can ask questions such as:

- What is SINAMICS S120?
- Explain the parameter number ranges in the Siemens S120/S150 List Manual.
- What are the possible causes and corrective actions for motor overheating?
- Explain a particular fault code using the uploaded Siemens manual.
- What information is available about a particular industrial equipment component?

🧪 Testing and Validation

The application was tested with different types of questions:

- General industrial equipment questions.
- Manual-specific questions.
- Troubleshooting and maintenance questions.
- Questions involving multiple uploaded manuals.
- Questions about information not available in the retrieved manual context.

The tests helped validate semantic retrieval, manual separation, source references, duplicate removal and context-based answer generation.

🔐 Responsible AI and Limitations

- Answers depend on the quality and content of uploaded manuals.
- The system uses retrieved manual context to generate responses.
- Information not found in the retrieved context should be reported as unavailable.
- Source references help users locate supporting manual pages.
- AI-generated responses should be verified against the original manufacturer documentation.
- This application supports industrial troubleshooting but does not replace qualified engineering judgement or official safety procedures.

🚀 Future Enhancements

- Fault-code-specific retrieval and troubleshooting.
- More precise page-level citations for individual recommendations.
- Improved retrieval evaluation.
- Additional industrial equipment manual support.
- Enhanced error handling and validation.

👩‍💻 Author

Divya Sagar Patil

AI / Machine Learning | Generative AI | Python

🎯 Project Objective

To develop an AI-powered industrial assistant that uses Generative AI and Retrieval-Augmented Generation to make technical manual searching and industrial troubleshooting more accessible and efficient.

---

IndusAssist AI – AI-Powered Industrial Equipment Troubleshooting & Maintenance Assistant
