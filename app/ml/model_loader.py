"""Single place that loads the InsightFace model used by the whole backend.

Default model is "buffalo_s" (~120 MB, fits Render's free 512 MB plan).
Set the FACE_MODEL env var to "antelopev2" or "buffalo_l" for higher accuracy
on bigger servers -- then re-run app/generate_metadata.py so the gallery
embeddings come from the same model.
"""
import os
import shutil

import insightface
from insightface.utils.storage import ensure_available

MODEL_NAME = os.getenv("FACE_MODEL", "buffalo_s")
MODEL_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "insightface")

# Only load what we use: saves memory on small servers
ALLOWED_MODULES = ["detection", "recognition", "landmark_2d_106"]

_face_app = None


def _ensure_model(name, root):
    """Download the model pack on first run and fix zips that extract into a nested folder."""
    model_path = ensure_available("models", name, root=root)
    nested = os.path.join(model_path, name)
    if os.path.isdir(nested):
        for f in os.listdir(nested):
            shutil.move(os.path.join(nested, f), os.path.join(model_path, f))
        os.rmdir(nested)


def get_face_app(det_size=(640, 640)):
    global _face_app
    if _face_app is None:
        _ensure_model(MODEL_NAME, MODEL_ROOT)
        _face_app = insightface.app.FaceAnalysis(
            name=MODEL_NAME,
            root=MODEL_ROOT,
            allowed_modules=ALLOWED_MODULES,
            providers=["CPUExecutionProvider"],
        )
        _face_app.prepare(ctx_id=-1, det_size=det_size)
        print(f"[INFO] Loaded InsightFace model: {MODEL_NAME}")
    return _face_app
