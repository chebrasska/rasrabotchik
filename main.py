import sys
import os
from utils import format_output, validate_input, get_timestamp
from config import VERSION, AUTHOR, load_config, save_config

def main():
    config = load_config()
    
    print("=" * 50)
    print(f"ПРИЛОЖЕНИЕ v{VERSION}")
    print(f"Автор: {AUTHOR}")
    print(f"Тема оформления: {config.get('theme', 'light')}")
    print(f"Язык: {config.get('language', 'ru')}")
    print("=" * 50)
    
    while True:
        print("\n--- ГЛАВНОЕ МЕНЮ ---")
        print("1. Ввести имя")
        print("2. Показать информацию")
        print("3. Настройки")
        print("4. Выход")
        
        choice = input("Выберите действие (1-4): ")
        
        if choice == "1":
            name = input("Введите ваше имя: ")
            if validate_input(name):
                timestamp = get_timestamp()
                result = format_output(f"Привет, {name}! Время входа: {timestamp}")
                print(result)
                

                with open("history.log", "a") as f:
                    f.write(f"{timestamp}: {name}\n")
                print("Записано в историю")
            else:
                print(" Ошибка: имя не может быть пустым")
        
        elif choice == "2":
            if os.path.exists("history.log"):
                print("\n--- ИСТОРИЯ ВХОДОВ ---")
                with open("history.log", "r") as f:
                    print(f.read())
            else:
                print("История пока пуста")
        
        elif choice == "3":
            print("\n--- НАСТРОЙКИ ---")
            new_theme = input(f"Тема (light/dark) [{config.get('theme')}]: ")
            new_lang = input(f"Язык (ru/en) [{config.get('language')}]: ")
            
            if new_theme:
                config['theme'] = new_theme
            if new_lang:
                config['language'] = new_lang
            
            save_config(config)
            print(" Настройки сохранены")
        
        elif choice == "4":
            print(" До свидания!")
            break
        
        else:
            print(" Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n Программа прервана пользователем")
        sys.exit(0)
    except Exception as e:
        print(f" Произошла ошибка: {e}")
        sys.exit(1)
