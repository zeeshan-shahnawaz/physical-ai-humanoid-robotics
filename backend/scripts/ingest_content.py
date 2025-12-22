"""Script to ingest book content into Qdrant."""
import os
import sys
from pathlib import Path
from typing import List, Dict
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    import markdown
    from bs4 import BeautifulSoup
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "markdown", "beautifulsoup4"])
    import markdown
    from bs4 import BeautifulSoup

from app.services.openai_service import OpenAIService
from app.services.qdrant_service import QdrantService
from app.core.config import settings

load_dotenv()


def extract_text_from_markdown(file_path: Path) -> List[Dict]:
    """Extract text chunks from markdown file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse markdown
    md = markdown.Markdown(extensions=['extra', 'codehilite'])
    html = md.convert(content)
    soup = BeautifulSoup(html, 'html.parser')
    
    # Extract text
    text = soup.get_text()
    
    # Split into chunks
    chunks = []
    chunk_size = settings.CHUNK_SIZE
    chunk_overlap = settings.CHUNK_OVERLAP
    
    # Get chapter/section info from path
    parts = file_path.parts
    chapter = parts[-1].replace('.md', '')
    section = parts[-2] if len(parts) > 1 else ""
    
    words = text.split()
    for i in range(0, len(words), chunk_size - chunk_overlap):
        chunk_words = words[i:i + chunk_size]
        chunk_text = ' '.join(chunk_words)
        
        if chunk_text.strip():
            chunks.append({
                "text": chunk_text,
                "chapter": chapter,
                "section": section,
                "page": str(file_path),
                "metadata": {
                    "file": str(file_path),
                    "chunk_index": len(chunks)
                }
            })
    
    return chunks


def ingest_book_content():
    """Ingest all book content into Qdrant."""
    # Get docs directory
    docs_dir = Path(__file__).parent.parent.parent / "docs"
    
    if not docs_dir.exists():
        print(f"Docs directory not found: {docs_dir}")
        return
    
    # Initialize services
    openai_service = OpenAIService()
    qdrant_service = QdrantService()
    
    # Find all markdown files
    md_files = list(docs_dir.rglob("*.md"))
    print(f"Found {len(md_files)} markdown files")
    
    all_chunks = []
    for md_file in md_files:
        print(f"Processing: {md_file}")
        chunks = extract_text_from_markdown(md_file)
        all_chunks.extend(chunks)
    
    print(f"Total chunks: {len(all_chunks)}")
    
    # Generate embeddings in batches
    batch_size = 100
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i + batch_size]
        texts = [chunk["text"] for chunk in batch]
        
        print(f"Generating embeddings for batch {i//batch_size + 1}...")
        embeddings = openai_service.get_embeddings(texts)
        
        print(f"Adding to Qdrant...")
        qdrant_service.add_documents(batch, embeddings)
        print(f"Added batch {i//batch_size + 1}")
    
    print("Ingestion complete!")


if __name__ == "__main__":
    ingest_book_content()

