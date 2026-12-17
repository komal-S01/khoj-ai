"""Single place that loads the InsightFace model used by the whole backend.

Default model is "buffalo_s" (~120 MB, fits Render's free 512 MB plan).
Set the FACE_MODEL env var to "antelopev2" or "buffalo_l" for higher accuracy
on bigger servers -- then re-run app/generate_metadata.py so the gallery
embeddings come from the same model.
"""
import os
import shutil

import onnxruntime
import insightface
from insightface.utils.storage import ensure_available

onnxruntime.set_default_logger_severity(3)  # hide ONNX Runtime warnings

MODEL_NAME = os.getenv("FACE_MODEL", "buffalo_s")
MODEL_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "insightface")

# Only load what we use: saves memory on small servers
ALLOWED_MODULES = ["detection", "recognition", "landmark_2d_106"]

# Model files we never use. FaceAnalysis opens *every* .onnx file in the folder
# before filtering by ALLOWED_MODULES, and opening the 143 MB 3D-landmark model
# pushes peak memory over 512 MB (Render free plan). So we delete them.
UNUSED_MODEL_FILES = ["1k3d68.onnx", "genderage.onnx"]


def _session_options():
    """Low-memory ONNX Runtime settings for a 512 MB server."""
    opts = onnxruntime.SessionOptions()
    opts.intra_op_num_threads = int(os.getenv("ORT_THREADS", "1"))
    opts.inter_op_num_threads = 1
    opts.enable_cpu_mem_arena = False  # don't keep a big memory pool reserved
    return opts


_face_app = None


def _ensure_model(name, root):
    """Download the model pack on first run and fix zips that extract into a nested folder."""
    model_path = ensure_available("models", name, root=root)
    nested = os.path.join(model_path, name)
    if os.path.isdir(nested):
        for f in os.listdir(nested):
            shutil.move(os.path.join(nested, f), os.path.join(model_path, f))
        os.rmdir(nested)
    for f in UNUSED_MODEL_FILES:
        path = os.path.join(model_path, f)
        if os.path.exists(path):
            os.remove(path)
    zip_path = model_path + ".zip"
    if os.path.exists(zip_path):
        os.remove(zip_path)


def get_face_app(det_size=(640, 640)):
    global _face_app
    if _face_app is None:
        _ensure_model(MODEL_NAME, MODEL_ROOT)
        _face_app = insightface.app.FaceAnalysis(
            name=MODEL_NAME,
            root=MODEL_ROOT,
            allowed_modules=ALLOWED_MODULES,
            providers=["CPUExecutionProvider"],
            sess_options=_session_options(),
        )
        _face_app.prepare(ctx_id=-1, det_size=det_size)
        print(f"[INFO] Loaded InsightFace model: {MODEL_NAME}")
    return _face_app
