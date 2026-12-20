"""
local_embedding_model.py
========================
A DeepEvalBaseEmbeddingModel wrapper around the same local, offline
HuggingFace/sentence-transformers embedder used in rag_agent.py.

Several DeepEval features (e.g. Synthesizer.generate_goldens_from_docs,
via ContextConstructionConfig) build and query embeddings internally and
default to OpenAI if no embedder is supplied. Pass an instance of this
class as `embedder=` wherever DeepEval accepts a DeepEvalBaseEmbeddingModel,
to avoid requiring OPENAI_API_KEY.
"""

from typing import List

from deepeval.models import DeepEvalBaseEmbeddingModel
from langchain_huggingface import HuggingFaceEmbeddings


class HuggingFaceEmbeddingModel(DeepEvalBaseEmbeddingModel):
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        super().__init__(model_name)

    def load_model(self):
        return HuggingFaceEmbeddings(model_name=self.name)

    def embed_text(self, text: str) -> List[float]:
        return self.model.embed_query(text)

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        return self.model.embed_documents(texts)

    async def a_embed_text(self, text: str) -> List[float]:
        return self.embed_text(text)

    async def a_embed_texts(self, texts: List[str]) -> List[List[float]]:
        return self.embed_texts(texts)

    def get_model_name(self) -> str:
        return f"{self.name} (local HuggingFace)"
