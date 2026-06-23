import threading

from app import socketio, app
from twitch_api import bot, run_bot_in_thread


def main() -> None:
    threading.Thread(target=run_bot_in_thread, args=(bot,), name="twitch_bot").start()
    socketio.run(app, host="0.0.0.0", port=8080)
    # Thread(target=socketio.run, args=(app,), kwargs={"host": "0.0.0.0", "port": 8080},name="twitch_bot",  daemon=True).start()


if __name__ == "__main__":
    main()