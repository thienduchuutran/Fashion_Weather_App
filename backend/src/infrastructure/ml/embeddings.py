"""Batch embedding helpers. Thin wrapper over FashionCLIPWrapper."""
from infrastructure.ml.fashion_clip import get_fashion_clip


def embed_image_batch(image_urls: list[str]) -> list[list[float]]:
    clip = get_fashion_clip()
    return [clip.embed_image_url(u) for u in image_urls]


def embed_text_batch(texts: list[str]) -> list[list[float]]:
    clip = get_fashion_clip()
    return [clip.embed_text(t) for t in texts]
