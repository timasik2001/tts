import os

model_root = "rvc_tts/weights"
speakers = {
    d[:-2]: d[-1] for d in os.listdir(model_root) if os.path.isdir(os.path.join(model_root, d))
}
print(speakers)