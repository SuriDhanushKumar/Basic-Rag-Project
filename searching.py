import os
from pathlib import Path
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import Document

load_dotenv(Path(__file__).resolve().parent / ".env")

client = QdrantClient(
    url=os.getenv("QDRANT_HOST"),
    api_key=os.getenv("QDRANT_API_KEY"),
    cloud_inference=True
)

query_text = "vegetarian dishes"

results = client.query_points(
    collection_name="items",
    query=Document(
        text=query_text,
        model="sentence-transformers/all-MiniLM-L6-v2"
    ),
    with_payload=True,
    limit=5,
)

for result in results.points:
    payload = result.payload or {}
    print(f"Item: {payload.get('item_name', 'N/A')}")
    print(f"Score: {result.score}")
    print(f"Description: {payload.get('description', 'N/A')}")
    print(f"Price: {payload.get('price', 'N/A')}")
    print("---")