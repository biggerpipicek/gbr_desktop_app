import json
import os

SETTINGS_FILE = "data/app_settings.json"

class AppSettings:
    @staticmethod
    def get_theme():
        """Reads the saved theme from the settings file, defaulting to Dark Mode."""
        if not os.path.exists(SETTINGS_FILE):
            return "Dark Mode"
        try:
            with open(SETTINGS_FILE, "r") as f:
                data = json.load(f)
                return data.get("theme", "Dark Mode")
        except Exception:
            return "Dark Mode"

    @staticmethod
    def save_theme(theme_name):
        """Saves the chosen theme name to the settings file."""
        os.makedirs(os.path.dirname(SETTINGS_FILE), exist_ok=True)
        try:
            with open(SETTINGS_FILE, "w") as f:
                json.dump({"theme": theme_name}, f, indent=4)
        except Exception as e:
            print(f"Failed to save settings: {e}")