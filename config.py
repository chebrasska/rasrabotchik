"""
КОНФИГУРАЦИЯ ПРИЛОЖЕНИЯ
Разработчик: Dev2 (расширение функционала)
"""

import json
import os
import datetime
from utils import read_json_file, write_json_file, get_timestamp

# Константы приложения
VERSION = "1.1"  # Dev2 обновил версию!
AUTHOR = "Команда 'Python-разработчики'"
CONFIG_FILE = "config.json"
HISTORY_FILE = "history.log"
STATS_FILE = "stats.json"

# Настройки по умолчанию
DEFAULT_CONFIG = {
    "theme": "light",
    "language": "ru",
    "show_timestamp": True,
    "history_size": 100,
    "auto_save": True,
    "color_scheme": "default"
}

class ConfigManager:
    """Класс для управления конфигурацией"""
    
    def __init__(self):
        self.config = self.load_config()
        self.stats = self.load_stats()
    
    def load_config(self):
        """Загружает конфигурацию из файла"""
        config = read_json_file(CONFIG_FILE)
        if config is None:
            print("⚙️  Создание конфигурации по умолчанию")
            config = DEFAULT_CONFIG.copy()
            self.save_config(config)
        return config
    
    def save_config(self, config=None):
        """Сохраняет конфигурацию в файл"""
        if config is not None:
            self.config = config
        write_json_file(CONFIG_FILE, self.config)
        print("💾 Конфигурация сохранена")
        self.update_stats('config_saves')
    
    def update_config(self, key, value):
        """Обновляет отдельный параметр"""
        self.config[key] = value
        self.save_config()
        return self.config
    
    def reset_config(self):
        """Сбрасывает к настройкам по умолчанию"""
        self.config = DEFAULT_CONFIG.copy()
        self.save_config()
        return self.config
    
    def load_stats(self):
        """Загружает статистику использования"""
        stats = read_json_file(STATS_FILE)
        if stats is None:
            stats = {
                'first_run': get_timestamp(),
                'total_runs': 0,
                'config_saves': 0,
                'history_entries': 0,
                'last_run': None
            }
        return stats
    
    def save_stats(self):
        """Сохраняет статистику"""
        write_json_file(STATS_FILE, self.stats)
    
    def update_stats(self, stat_name):
        """Обновляет счетчик статистики"""
        if stat_name in self.stats:
            self.stats[stat_name] += 1
        else:
            self.stats[stat_name] = 1
        self.stats['last_run'] = get_timestamp()
        self.save_stats()
    
    def record_run(self):
        """Записывает запуск программы"""
        self.stats['total_runs'] += 1
        self.stats['last_run'] = get_timestamp()
        self.save_stats()
    
    def add_history_entry(self, name):
        """Добавляет запись в историю"""
        timestamp = get_timestamp()
        entry = f"{timestamp}: {name}\n"
        
        with open(HISTORY_FILE, "a") as f:
            f.write(entry)
        
        self.update_stats('history_entries')
        
        # Обрезаем историю если нужно
        self.trim_history()
    
    def trim_history(self):
        """Обрезает историю до максимального размера"""
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r") as f:
                lines = f.readlines()
            
            max_size = self.config.get('history_size', 100)
            if len(lines) > max_size:
                with open(HISTORY_FILE, "w") as f:
                    f.writelines(lines[-max_size:])
    
    def get_history(self):
        """Возвращает историю входов"""
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r") as f:
                return f.readlines()
        return []
    
    def clear_history(self):
        """Очищает историю"""
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
        self.update_stats('history_clears')
        return True
    
    def export_config(self, filename):
        """Экспортирует конфигурацию в файл"""
        write_json_file(filename, self.config)
        return True
    
    def import_config(self, filename):
        """Импортирует конфигурацию из файла"""
        config = read_json_file(filename)
        if config:
            self.config = config
            self.save_config()
            return True
        return False

# Создаем глобальный экземпляр менеджера
config_manager = ConfigManager()

# Для обратной совместимости оставляем старые функции
def load_config():
    return config_manager.config

def save_config(config):
    config_manager.save_config(config)

def update_config(key, value):
    return config_manager.update_config(key, value)

def reset_config():
    return config_manager.reset_config()
