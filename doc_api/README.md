🧠 Conversational RAG Backend (FastAPI)

A production-ready backend system implementing document ingestion and a custom conversational RAG pipeline, built using FastAPI, LLMs, vector databases, Redis, and SQL/NoSQL storage.

This project satisfies all constraints specified by Palm Mind Technology and follows clean, modular, and scalable backend architecture.

🚀 Features
1. Document Ingestion API

Upload .pdf and .txt files

Text extraction

Two selectable chunking strategies

Fixed-size chunking

Recursive/semantic chunking

Embedding generation using LLM embeddings

Vector storage using:

Pinecone

Metadata persistence in PostgreSQLdatabase

2. Conversational RAG API

Custom RAG implementation

Manual retrieval + context injection

Multi-turn conversation handling

Redis-based chat memory

LLM-driven response generation

3. Interview Booking via LLM

LLM detects booking intent from natural language

Extracts:

Name

Email

Date

Time

Stores booking information in database

Works seamlessly inside conversation flow

🏗️ Tech Stack
Layer	Technology
API Framework	FastAPI
Language	Python 3.10+
LLM Provider  OpenRouter
Embeddings	Sentence Transformers
Vector DB	Pinecone
Chat Memory	Redis
Metadata DB	PostgreSQL
File Parsing	PyPDF
Validation	Pydantic
Async	asyncio, async SQLAlchemy


📁 Project Structure
.
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── ingestion.py
│   │   ├── chat.py
│   │   └── booking.py
│   ├── core/
│   │   ├── config.py
│   │   ├── llm.py
│   │   └── embeddings.py
│   ├── rag/
│   │   ├── retriever.py
│   │   ├── generator.py
│   │   └── pipeline.py
│   ├── memory/
│   │   └── redis_memory.py
│   ├── vectorstore/
│   │   └── qdrant.py
│   ├── chunking/
│   │   ├── fixed.py
│   │   └── recursive.py
│   ├── db/
│   │   ├── models.py
│   │   └── session.py
│   ├── prompts/
│   │   └── prompts.py
│   └── utils/
│       └── file_loader.py
├── requirements.txt
├── .env.example
└── README.md

🔌 API Endpoints
📄 Document Ingestion
POST /ingest


Form Data

file: PDF/TXT

chunking_strategy: fixed | recursive

💬 Conversational RAG
POST /chat


Body

{
  "session_id": "abc123",
  "query": "Tell me about the uploaded document"
}

📅 Interview Booking

Handled implicitly through conversation:

"I want to book an interview tomorrow at 3 PM"


LLM extracts booking details and stores them automatically.

🧠 Custom RAG Flow

User query

Retrieve chat history from Redis

Generate query embedding

Vector similarity search

Inject retrieved context into prompt

Generate response using LLM

Update Redis memory

🔒 Constraints Compliance

✅ No FAISS
✅ No Chroma
✅ No UI
✅ No RetrievalQAChain
✅ Clean modular architecture
✅ Typed Python + Pydantic
✅ Industry-standard structure

⚙️ Setup Instructions
1. Clone Repository
git clone https://github.com/HimamshuBhattarai/Palm-Mind.git
cd doc_api

2. Create Virtual Environment
python -m venv venv
venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Configure Environment Variables
cp .env.example .env


Add:

PINECONE_API_KEY=
PINECONE_INDEX_NAME=

DATABASE_URL=

OPENROUTER_API=

REDIS_HOST=localhost
REDIS_PORT=6379

5. Run Server
uvicorn app.main:app --reload

## 📸 Screenshots

![Database](app\docs\1.png)

![Vector Database](app\docs\3.png)

🧪 Testing

Swagger UI: http://127.0.0.1:8000/docs

Redis inspection using redis-cli

Vector DB dashboard (Pinecone)

📌 Future Enhancements

Role-based access control

File versioning

Streaming LLM responses

Observability with tracing/logging


👤 Author

Himamshu Bhattarai
Computer Science Undergraduate
AI / ML / Backend Engineering