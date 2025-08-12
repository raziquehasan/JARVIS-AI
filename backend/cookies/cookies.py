# backend/cookies/cookies.py

import os
from hugchat.login import Login

class CookieManager:
    def __init__(self, email: str, password: str):
        self.email = email
        self.password = password
        self.cookie_dir = os.path.dirname(os.path.abspath(__file__))  # cookies folder path
        if not os.path.exists(self.cookie_dir):
            os.makedirs(self.cookie_dir)
        self.cookie_path = os.path.join(self.cookie_dir, f"{self.email}.json")

    def login_and_save_cookies(self):
        sign = Login(self.email, self.password)
        cookies = sign.login(cookie_dir_path=self.cookie_dir, save_cookies=True)
        print(f"Cookies saved at: {self.cookie_path}")
        return cookies.get_dict()

    def load_cookies(self):
        if os.path.exists(self.cookie_path):
            print(f"Loading cookies from {self.cookie_path}")
            return self.cookie_path
        else:
            print("Cookie file not found, please login first.")
            return None
