from qdrant_client import QdrantClient, models
import os


client = QdrantClient(url=os.getenv("QDRANT_URL"))


collection_name = "docs_search"

if client.collection_exists(collection_name=collection_name):
    client.delete_collection(collection_name=collection_name)

client.create_collection(
    collection_name=collection_name,
    vectors_config={
        "dense": models.VectorParams(size=384,distance=models.Distance.COSINE),
        "colbert": models.VectorParams(size=128,distance=models.Distance.COSINE,multivector_config=models.MultiVectorConfig(
                comparator=models.MultiVectorComparator.MAX_SIM
            ),
            hnsw_config=models.HnswConfigDiff(m=0)
        )
    },
    sparse_vectors_config={
        "sparse": models.SparseVectorParams(
            index=models.SparseIndexParams(on_disk=False)
        )
    }
)

print(f"Collection '{collection_name}' created successfully.")