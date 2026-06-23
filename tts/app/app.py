from pathlib import Path
import io
import os
import json

from flask import Flask, render_template, send_file, request, jsonify
from flask_socketio import SocketIO

# from twitch_api import Bot, bot, run_bot_in_thread, close_bot
from configs import speakers, ozvuchka_config, save_config, update_speakers, model_root

app = Flask(__name__)
socketio = SocketIO(app)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        return ret_data()
    return render_template("index.html")

@app.route("/tmp", methods=["POST"])
def tmp():
    buff = io.BytesIO(request.get_data())
    return send_file(buff, mimetype="audio/mpeg", max_age=0)

@app.route("/changevolume", methods=["POST"])
def changevolume():
    data = request.json
    try:
        ozvuchka_config["volume"] = int(data["volume"])
        save_config()
    except:
        ...
    return ret_data()

@app.route("/changespeaker", methods=["POST"])
def changespeaker():
    data = request.json
    try:
        ozvuchka_config["speaker"] = data["speaker"]
        save_config()
    except:
        ...
    return ret_data()

@app.route("/changetwitch", methods=["POST"])
def changetwitch():
    # global bot
    # data = request.json
    # ozvuchka_config["twitch"] = data["twitch"]
    # save_config()
    # close_bot(bot)
    # bot = Bot(ozvuchka_config["twitch"])
    # Thread(target=run_bot_in_thread, args=(bot,)).start()
    # bot.loop.run_until_complete(bot.close())
    return ret_data()

@app.route("/changeviewervoice", methods=["POST"])
def changeviewervoice():
    data = request.json
    try:
        ozvuchka_config["viewers"][data["viewer"]] = data["voice"]
        save_config()
    except Exception as ex:
        print(ex)
    return ret_data()

@app.route("/delviewer", methods=["POST"])
def delviewer():
    data = request.json
    try:
        del ozvuchka_config["viewers"][data["viewer"]]
        save_config()
    except:
        ...
    return ret_data()

@app.route("/addviewer", methods=["POST"])
def addviewer():
    data = request.json
    nick = data["viewer"].lower().strip()
    try:
        if nick not in ozvuchka_config["viewers"] and nick:
            ozvuchka_config["viewers"][nick] = list(speakers)[0]
            save_config()
    except:
        ...
    return ret_data()

@app.route("/updatespeakers", methods=["POST"])
def updatespeakers():
    data = request.json
    update_speakers()
    if not data: 
        if ozvuchka_config["speaker"] not in speakers:
            ozvuchka_config["speaker"] = list(speakers)[0]
            save_config()
    else: 
        if data["voice"] not in speakers:
            print(speakers)
            ozvuchka_config["viewers"][data["viewer"]] = list(speakers)[0]
            save_config()
    return ret_data()

@app.route("/changemodelvoice", methods=["POST"])
def changemodelvoice():
    data = request.json
    json_path = f"{model_root}/{data['model']}/config.json"
    config = json.load(open(json_path, "r"))
    config["tts_voice"] = data["voice"]
    json.dump(config, open(json_path, "w"))
    return ret_data()

@app.route("/changemodelupkey", methods=["POST"])
def changemodelupkey():
    data = request.json
    print(data)
    json_path = f"{model_root}/{data['model']}/config.json"
    config = json.load(open(json_path, "r"))
    config["f0_up_key"] = int(data["f0_up_key"])
    json.dump(config, open(json_path, "w"))
    return ret_data()

@app.route("/changemodelspeed", methods=["POST"])
def changemodelspeed():
    data = request.json
    print(data)
    json_path = f"{model_root}/{data['model']}/config.json"
    config = json.load(open(json_path, "r"))
    config["speed"] = int(data["speed"])
    json.dump(config, open(json_path, "w"))
    return ret_data()

@app.route("/favicon")
def favicon():
    return send_file(fr"{Path.cwd()}\app\static\images\bogdan.ico", mimetype="image/gif")

@app.route("/sanya")
def sanya():
    return send_file(fr"{Path.cwd()}\app\static\images\yoda.png", mimetype="image/gif")

@app.route("/brand")
def brand():
    return send_file(fr"{Path.cwd()}\app\static\images\brand.png", mimetype="image/gif")

@app.route("/viber")
def viber():
    return send_file(fr"{Path.cwd()}\app\static\images\viber.png", mimetype="image/gif")

@app.route("/skype")
def skype():
    return send_file(fr"{Path.cwd()}\app\static\images\skype.png", mimetype="image/gif")

@app.route("/gosuslugi")
def gosuslugi():
    return send_file(fr"{Path.cwd()}\app\static\images\gosuslugi.png", mimetype="image/gif")

@app.route("/odnoclassniki")
def odnoclassniki():
    return send_file(fr"{Path.cwd()}\app\static\images\odnoclassniki.png", mimetype="image/gif")

@app.route("/icq")
def icq():
    return send_file(fr"{Path.cwd()}\app\static\images\icq.png", mimetype="image/gif")

@app.route("/dimas")
def dimas():
    return send_file(fr"{Path.cwd()}\app\static\images\dimas.jpg", mimetype="image/gif")

def ret_data():
    models = {
        d: None for d in os.listdir(model_root) if os.path.isdir(os.path.join(model_root, d))
    }
    for key in models:

        models[key] = json.load(open(f"{model_root}/{key}/config.json"))
    return jsonify({
        **ozvuchka_config,
        "models": models,
        "speakers": list(speakers)
    })

