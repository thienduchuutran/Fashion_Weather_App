"""
FashionCLIP wrapper.

Phase 0: ml_enabled=False → all methods return mock values.
Phase 1: ml_enabled=True → loads the actual model via transformers.

The interface is fixed. Callers never check `ml_enabled` themselves.
This stub lets the rest of the codebase be written now and have ML
plugged in without touching call sites.
"""
from config import get_settings

settings = get_settings()


class FashionCLIPWrapper:
    def __init__(self) -> None:
        self._model = None
        self._processor = None
        if settings.ml_enabled:
            self._load_model()

    def _load_model(self) -> None:
        # TODO(phase1):
        # from transformers import CLIPModel, CLIPProcessor
        # self._model = CLIPModel.from_pretrained(settings.fashion_clip_model_name)
        # self._processor = CLIPProcessor.from_pretrained(settings.fashion_clip_model_name)
        pass

    def embed_image_url(self, image_url: str) -> list[float]:
        """Returns a 512-dim embedding vector for an image URL."""
        if not settings.ml_enabled:
            return [0.0] * 512
        raise NotImplementedError("Phase 1: implement real image embedding")

    def embed_text(self, text: str) -> list[float]:
        """Returns a 512-dim embedding vector for a text description."""
        if not settings.ml_enabled:
            return [0.0] * 512
        raise NotImplementedError("Phase 1: implement real text embedding")

    def compute_similarity(
        self, embedding_a: list[float], embedding_b: list[float]
    ) -> float:
        """Cosine similarity between two embeddings. Returns 0.0–1.0."""
        if not settings.ml_enabled:
            return 0.5
        raise NotImplementedError("Phase 1: implement cosine similarity")


_fashion_clip_instance: FashionCLIPWrapper | None = None


def get_fashion_clip() -> FashionCLIPWrapper:
    global _fashion_clip_instance
    if _fashion_clip_instance is None:
        _fashion_clip_instance = FashionCLIPWrapper()
    return _fashion_clip_instance
