import re
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from pypdf import PdfReader
from pathlib import Path
from enum import Enum
from typing import List

router = APIRouter(prefix="/data", tags=["Document Processing"])

class ChunkRequest(BaseModel):
    chunk_method: str = "fixed"
    chunk_size: int = 500

class ChunkResponse(BaseModel):
    chunks: List[str]
    chunk_method: str
    total_chunks: int


class Chunkmethod(str, Enum):
    FIXED = "fixed"
    SEMANTIC = "semantic"
    
    
class Chunker:
    def __init__(self, file:str, chunk_method: Chunkmethod = Chunkmethod.FIXED):
        self.file_path = Path(file)
        self.chunk_method = chunk_method
        
        if not self.file_path.exists():
            raise FileNotFoundError(f"Please check the{file}, it isn't available")
        
        self.text = self.extract_file()
        
    def extract_file(self)-> str:
        file_type = self.file_path.suffix.lower()
        
        if file_type == ".txt":
            return self.extract_text()
        elif file_type == ".pdf":
            return self.extract_pdf()
        else:
            raise ValueError("File type isn't supported by my system")
        
        
    def extract_text(self)-> str:
        with open(self.file_path, "r", encoding="utf-8") as f:
            return f.read()
        
    
    def extract_pdf(self)->str:
        reader = PdfReader(self.file_path)
        extracted_text = []
        
        for i in reader.pages:
            text = i.extract_text()
            if text:
                extracted_text.append(text)

        return "\n".join(extracted_text)
    
    
    def fixed_chunking(self, chunk_size: int) -> List[str]:
        text = self.text
        chunks = []

        for i in range(0, len(text), chunk_size):
            chunks.append(text[i:i + chunk_size])

        return chunks
    
    
    def semantic_chunking(self, max_chunk_size: int = 500) -> list[str]:
        """
        Semantic chunking using paragraphs and sentences.
        """

        text = self.text.strip()
        chunks = []

        # Step 1: split by paragraphs
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

        for para in paragraphs:
            # If paragraph is small enough, keep it
            if len(para) <= max_chunk_size:
                chunks.append(para)
                continue

            # Step 2: split long paragraph into sentences
            sentences = re.split(r'(?<=[.!?])\s+', para)
            current_chunk = ""

            for sentence in sentences:
                if len(current_chunk) + len(sentence) <= max_chunk_size:
                    current_chunk += " " + sentence
                else:
                    chunks.append(current_chunk.strip())
                    current_chunk = sentence

            if current_chunk:
                chunks.append(current_chunk.strip())

        return chunks



@router.post("/chunker", response_model=ChunkResponse)
async def chunk_file(file: UploadFile = File(...), chunk_method: str = "semantic", chunk_size: int = 500):
    """
    Upload a file and chunk it based on the specified method.
    Supported formats: .txt, .pdf
    """
    try:
        # Save uploaded file temporarily
        file_path = Path(f"temp_{file.filename}")
        contents = await file.read()
        file_path.write_bytes(contents)
        
        # Create chunker instance
        chunker = Chunker(str(file_path), chunk_method=chunk_method)
        
        # Chunk the file
        if chunk_method == "fixed":
            chunks = chunker.fixed_chunking(chunk_size)
        elif chunk_method == "semantic":
            chunks = chunker.semantic_chunking()
        else:
            raise ValueError(f"Unknown chunk method: {chunk_method}")
        
        # Clean up temp file
        file_path.unlink()
        
        return ChunkResponse(
            chunks=chunks,
            chunk_method=chunk_method,
            total_chunks=len(chunks)
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")
        
        
    
    
            
        