import os
from hugchat import hugchat
from hugchat.login import Login

chatbot = None

def init_chatbot():
    global chatbot
    EMAIL = os.getenv("HF_EMAIL")
    PASSWD = os.getenv("HF_PASSWD")
    if not EMAIL or not PASSWD:
        raise ValueError("Please set HF_EMAIL and HF_PASSWD environment variables")

    cookie_path_dir = "./backend/cookies/"  # ensure this folder exists
    sign = Login(EMAIL, PASSWD)
    cookies = sign.login(cookie_dir_path=cookie_path_dir, save_cookies=True)
    chatbot = hugchat.ChatBot(cookies=cookies.get_dict())

def chatBot(query):
    global chatbot
    if chatbot is None:
        init_chatbot()
    response_gen = chatbot.chat(query, stream=False)
    response = response_gen.wait_until_done()
    return response
