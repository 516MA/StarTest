from .actor import Actor
from src.tools.config_manager import settings as global_config


class Merchant_Actor(Actor):
    def __init__(self):
        super().__init__()
        current_env = global_config.get()
        self.set("apiKey", current_env.get("user"))
        self.set("apiSecret", current_env.get("password"))
        self.set("id", current_env.get("merchant_id"))
        self.set("userId", None)

    def set_merchant_id(self, merchant_id):
        self.set("id", merchant_id)

    def get_merchant_id(self):
        return self.get("id")

    def set_user_id(self, user_id):
        self.set("userId", user_id)

    def get_user_id(self):
        return self.get("userId")

    def get_user(self):
        return self.get("apiKey")

    def get_password(self):
        return self.get("apiSecret")

    def set_token_merchant(self, token):
        self.set("token_merchant", token)

    def get_token_merchant(self):
        return self.get("token_merchant")

    def set_token_user_for_merchant(self, token):
        self.set("token_user_for_merchant", token)

    def get_token_user_for_merchant(self):
        return self.get("token_user_for_merchant")

    def clone(self):
        return Merchant_Actor()
