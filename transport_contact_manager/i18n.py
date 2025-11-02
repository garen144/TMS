import json
import os

class I18n:
    def __init__(self, language="fr"):
        self.language = language
        self.locales = {}
        self.load_locales()

    def load_locales(self):
        for lang in ["en", "fr"]:
            path = os.path.join(os.path.dirname(__file__), "locales", f"{lang}.json")
            with open(path, "r", encoding="utf-8") as f:
                self.locales[lang] = json.load(f)

    def get(self, key):
        return self.locales[self.language].get(key, key)

    def set_language(self, language):
        self.language = language
