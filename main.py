import asyncio
import pywebio
from pywebio import start_server
from pywebio.input import *
from pywebio.output import *
from pywebio.session import defer_call, info as session_info, run_async, run_js

chat_msgs = []
online_users = set()

MAX_MESSAGES_COUNT = 100

pywebio.config(title='Ватсап🗣🗣🗣🔥🔥🔥')

async def main():
    global chat_msgs

    msg_box = output()
    put_scrollable(msg_box, height=300, keep_bottom=True)
    loginned = False
    nickname = await input("Войти в чат", required=True, placeholder="Ваше имя", validate=lambda n: "Такой ник уже используется!" if n in online_users or n == '📢' else None)
    password = await input("Пароль")
    if(nickname=="Макар" and password=="dHNKkgm8-R2eFge"):
        online_users.add(nickname)
        chat_msgs.append(('📢', f'`{nickname}` присоединился к чату!'))
        msg_box.append(put_markdown(f'📢 `{nickname}` присоединился к чату'))
        loginned = True
    else:
        put_markdown("Fuck you!!!")

    refresh_task = run_async(refresh_msg(nickname, msg_box))

    while loginned:
        data = await input_group("💭 Новое сообщение", [
            input(placeholder="Текст сообщения ...", name="msg"),
            actions(name="cmd", buttons=["Отправить", {'label': "Выйти из чата", 'type': 'cancel'}])
        ], validate = lambda m: ('msg', "Введите текст сообщения!") if m["cmd"] == "Отправить" and not m['msg'] else None)

        if data is None:
            break

        msg_box.append(put_markdown(f"`{nickname}`: {data['msg']}"))
        chat_msgs.append((nickname, data['msg']))

    refresh_task.close()

async def refresh_msg(nickname, msg_box):
    global chat_msgs
    last_idx = len(chat_msgs)

    while True:
        await asyncio.sleep(1)
        
        for m in chat_msgs[last_idx:]:
            if m[0] != nickname: # if not a message from current user
                msg_box.append(put_markdown(f"`{m[0]}`: {m[1]}"))
        
        # remove expired
        if len(chat_msgs) > MAX_MESSAGES_COUNT:
            chat_msgs = chat_msgs[len(chat_msgs) // 2:]
        
        last_idx = len(chat_msgs)

if __name__ == "__main__":
    start_server(main, debug=True, port=8080, cdn=False)