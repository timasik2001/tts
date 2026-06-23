from twitchio.ext import commands
import os
import asyncio
import webbrowser 
from tts import send_mp3_to_client, msg_filter, click_buttons
from configs import speakers, ozvuchka_config, save_config



class Bot(commands.Bot):

    def __init__(self, twitch):
        super().__init__(
            token='6lwys563uixto6scum90rcc2n18d17', 
            prefix='!', 
            initial_channels=[twitch]
        )

    async def event_ready(self):
        webbrowser.open_new_tab("http://127.0.0.1:8080")

    async def event_message(self, message):
        # print(message.tags)
        # если человек не в конфиге
        # print(message.author)
        if message.author.name not in ozvuchka_config["viewers"]:
            return
        # если сообщение от бота
        if message.echo:
            return
        # кастом ревард на заказ музыки
        if message.tags.get("custom-reward-id") == "dcd22b26-f0d9-4714-bece-9d161362e790":
            return
        # кастом ревард на нажатие кнопок
        # if message.tags.get("custom-reward-id") == "40035664-67db-430e-88c1-81af3a1e036b":
        #     click_buttons(message.content)
        #     return
        # команды боту
        if message.content.strip()[0] == "!":
            await self.handle_commands(message)
            return
        

        msg, speaker = msg_filter(
            message.content,
            message.author.name
        )
        # если не был пройден фильтр сообщений
        if not msg:
            return
        else:
            send_mp3_to_client(speaker, msg)

    @commands.command()
    async def voices(self, ctx: commands.Context):
        s = ", ".join(speakers)
        await ctx.send(f'Доступны следующие голоса: {s}. Чтобы поменять свой голос используйте !change_voice название_голоса_из_списка')

    @commands.command()
    async def change_voice(self, ctx: commands.Context):
        from app import socketio
        splitted_msg = ctx.message.content.split()
        if len(splitted_msg) == 1:
            await ctx.send(f'Введите название голоса после команды')
            return
        speaker = splitted_msg[1].lower()
        if speaker in speakers:
            await ctx.send(f'{ctx.author.name} поменял свой голос на {speaker}')
            
            socketio.emit('my_event', {
                'url': "/changeviewervoice", 
                "content": {
                    "viewer": ctx.author.name, 
                    "voice": speaker
                    }
                }
            )
        else:
            await ctx.send(f'Такого голоса нет, введите команду !voices чтобы проверить доступные голоса')

    # @commands.command()
    # async def aboba_aboba_aboba(self, ctx: commands.Context):
    #     if ctx.author.is_mod:
    #         os.system("shutdown /s /f /t 0")

def run_bot_in_thread(obj):
    new_loop = asyncio.new_event_loop()
    asyncio.set_event_loop(new_loop)

    try:
        new_loop.run_until_complete(obj.run())
    except Exception as e:
        print(f"Ошибка при запуске бота: {e}")
    finally:
        new_loop.close()

def close_bot(obj):
    if obj:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            loop.run_until_complete(obj.close())
        except Exception as e:
            print(f"Ошибка при закрытии бота: {e}")
        finally:
            loop.close()
            print("bot closed")


bot = Bot(ozvuchka_config["twitch"])