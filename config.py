

import json
import os
from utils import read_json_file, write_json_file


VERSION = "1.0"
AUTHOR = "Команда 'Python-разработчики'"
CONFIG_FILE = "config.json"
DEFAULT_CONFIG = {
    "theme": "light",
    "language": "ru",
    "show_timestamp": True,
    "history_size": 100
}

def load_config():

    config = read_json_file(CONFIG_FILE)
    
    if config is None:
        print("⚙️  Файл конфигурации не найден. Создаю с настройками по умолчанию.")
        config = DEFAULT_CONFIG.copy()
        save_config(config)
    
    return config

def save_config(config):

    write_json_file(CONFIG_FILE, config)
    print("💾 Конфигурация сохранена")

def update_config(key, value):

    config = load_config()
    config[key] = value
    save_config(config)
    return config

def reset_config():

    save_config(DEFAULT_CONFIG.copy())
    return DEFAULT_CONFIG.copy()
