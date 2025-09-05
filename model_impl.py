# model_impl.py
# Aquí cargas tu modelo y defines predict_label(model, pil_img)

from typing import Any
import os

# ========== Opción A: PyTorch ==========
# import torch
# from torchvision import transforms

# def load_model() -> Any:
#     path = os.getenv("MODEL_PATH", "models/tu_modelo.pt")
#     model = torch.jit.load(path, map_location="cpu")  # o torch.load(...)
#     model.eval()
#     return model
#
# def predict_label(model, pil_img):
#     tfm = transforms.Compose([
#         transforms.Resize((224, 224)),
#         transforms.ToTensor(),
#         transforms.Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])
#     ])
#     x = tfm(pil_img).unsqueeze(0)  # shape [1,3,224,224]
#     with torch.no_grad():
#         y = model(x)               # logits o probs
#         prob_fake = float(y.squeeze().sigmoid().item())  # ej. binario
#     return "FALSA" if prob_fake >= 0.5 else "VERDADERA"

# ========== Opción B: TensorFlow/Keras ==========
# import tensorflow as tf
# import numpy as np
#
# def load_model() -> Any:
#     path = os.getenv("MODEL_PATH", "models/tu_modelo.keras")
#     return tf.keras.models.load_model(path)
#
# def predict_label(model, pil_img):
#     img = pil_img.resize((224,224))
#     x = np.asarray(img, dtype="float32")/255.0
#     x = np.expand_dims(x, axis=0)  # [1,224,224,3]
#     prob_fake = float(model.predict(x, verbose=0).squeeze())
#     return "FALSA" if prob_fake >= 0.5 else "VERDADERA"

# ========== Opción C: ONNX Runtime ==========
# import onnxruntime as ort
# import numpy as np
#
# def load_model() -> Any:
#     path = os.getenv("MODEL_PATH", "models/tu_modelo.onnx")
#     return ort.InferenceSession(path, providers=["CPUExecutionProvider"])
#
# def predict_label(session, pil_img):
#     img = pil_img.resize((224,224))
#     x = np.asarray(img, dtype="float32")/255.0
#     x = np.transpose(x, (2,0,1))   # [3,224,224] si el modelo espera NCHW
#     x = np.expand_dims(x, axis=0)  # [1,3,224,224]
#     inp = {session.get_inputs()[0].name: x}
#     y = session.run(None, inp)[0]
#     prob_fake = float(y.squeeze()) # ajusta según tu salida
#     return "FALSA" if prob_fake >= 0.5 else "VERDADERA"

# ========== Dummy por mientras ==========
def load_model() -> Any:
    # Aquí podrías devolver config o thresholds si lo necesitas
    return {"threshold": 0.5}

def predict_label(_model, pil_img):
    # TODO: Reemplázame por tu inferencia real.
    # Para que pruebes end-to-end, alterno por tamaño de imagen:
    w, h = pil_img.size
    return "FALSA" if (w*h) % 2 == 0 else "VERDADERA"
