# Fix Qdrant Dimension Error

## Problem
Qdrant collection was created with 1536 dimensions (OpenAI) but we're using 384 (free embeddings).

## Solution
The code now automatically fixes this! Just run ingestion again:

```powershell
python scripts/ingest_content.py
```

The code will:
1. Detect wrong dimension
2. Delete old collection
3. Create new collection with correct dimension (384)
4. Add all documents

## Manual Fix (if needed)

If automatic fix doesn't work, manually delete the collection:

```python
from qdrant_client import QdrantClient
from app.core.config import settings

client = QdrantClient(
    url=settings.QDRANT_URL,
    api_key=settings.QDRANT_API_KEY,
)
client.delete_collection(collection_name=settings.QDRANT_COLLECTION_NAME)
print("Collection deleted! Now run ingestion again.")
```

Then run ingestion again.

