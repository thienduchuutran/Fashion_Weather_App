# ML Pipeline

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available.

## Phase plan

- **Phase 0 (now)**: `ml_enabled = false`. All `FashionCLIPWrapper` methods return mocked values (`embed_*` → zero vector, `compute_similarity` → 0.5). No model loaded. Scoring uses pure-Python heuristics in `domain/scoring/`.
- **Phase 1**: `ml_enabled = true`. Load `patrickjohncyh/fashion-clip` via `transformers`. Precompute 512-dim embeddings for every outfit, store in `outfits.embedding` (pgvector). Enable outfit-vs-text similarity for trend matching.
- **Phase 2**: Contrastive fine-tune on `user_feedback` signal. Replace `outfit_ranker.rank_outfits` with a learned scorer behind the same interface.

## Where things live

- `backend/src/infrastructure/ml/fashion_clip.py` — the wrapper (Phase 0 stub included).
- `backend/src/infrastructure/ml/embeddings.py` — helpers for batch embed + similarity.
- `ml/notebooks/` — exploration notebooks. Not part of runtime.
- `ml/training/contrastive_finetune.py` — Phase 2 fine-tune script.
- `ml/scripts/precompute_embeddings.py` — Phase 1 batch job to populate `outfits.embedding`.

## Interface contract

Callers **never** check `ml_enabled` themselves. They always call through `get_fashion_clip()` and trust the wrapper. This is what lets the rest of the app be written now and have ML swapped in later without touching call sites.

```python
clip = get_fashion_clip()
vec = clip.embed_image_url(outfit.image_url)    # 512-d list[float]
sim = clip.compute_similarity(vec_a, vec_b)     # 0.0–1.0
```

## Cost discipline

- No paid inference APIs. Everything runs on the Railway box.
- Batch embedding jobs run in a worker, not in request path.
- FashionCLIP base model fits in Railway's free-tier memory; verify before enabling.
