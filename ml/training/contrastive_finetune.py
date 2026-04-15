"""
Contrastive fine-tune of FashionCLIP on user_feedback signal.

Phase 2. This file is a placeholder so the directory exists and
the intent is captured. Do not run in Phase 0 — there is no model
loaded and no feedback data yet.

Plan:
1. Export `user_feedback` joined with `recommendations` and `outfits` into a dataset.
2. Positive pairs: (outfit_image, liked/saved/wore_it).
3. Negative pairs: (outfit_image, disliked/skipped).
4. Fine-tune the vision projection head only (freeze the backbone).
5. Save the updated state_dict to ml/models/fashion_clip_ft_{date}.pt.
6. Swap in via `settings.fashion_clip_model_name` once validated.
"""

if __name__ == "__main__":
    raise SystemExit("Phase 2 only — not runnable in Phase 0")
