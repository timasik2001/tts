from json import load, dump
import os
from pathlib import Path

model_root = "rvc_tts/weights"
speakers = {
    d for d in os.listdir(model_root) if os.path.isdir(os.path.join(model_root, d))
}
ozvuchka_config = {
    "speaker": "артас",
    "twitch": "cwdt176",
    "volume": 30,
    "viewers": {},
}

PATH = fr"{Path.cwd()}/ozvuchka_config.json"

def save_config() -> None:
    dump(ozvuchka_config, open(PATH, "w", encoding="utf-8"), indent=4)

def update_speakers() -> None:
    s = set()
    for root, dirs, files in os.walk(model_root):
        for _dir in dirs:
            s.add(_dir)
    if s != speakers:
        speakers.clear()
        for sp in s:
            speakers.add(sp)

update_speakers()
try:
    ozvuchka_config = load(open(PATH, "r", encoding="utf-8"))
except Exception as ex:
    save_config()
