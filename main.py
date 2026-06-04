"""
ОСНОВНОЙ МОДУЛЬ ПРИЛОЖЕНИЯ
Разработчик: Dev1 (улучшение интерфейса)
"""

import sys
import os
from utils import format_output, validate_input, get_timestamp
from config import VERSION, AUTHOR, load_config, save_config

# Импортируем rich для красивого вывода
try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.prompt import Prompt
    from rich import print as rprint
    RICH_AVAILABLE = True
    console = Console()
except ImportError:
    RICH_AVAILABLE = False
    print("⚠️  Для лучшего отображения установите rich: pip install rich")

def print_header():
    """Красивый заголовок с rich или обычный"""
    if RICH_AVAILABLE:
        console.print(Panel.fit(
            f"[bold cyan]ПРИЛОЖЕНИЕ v{VERSION}[/bold cyan]\n"
            f"[yellow]Автор: {AUTHOR}[/yellow]",
            title="🚀 Python Team Project",
            border_style="green"
        ))
    else:
        print("=" * 50)
        print(f"ПРИЛОЖЕНИЕ v{VERSION}")
        print(f"Автор: {AUTHOR}")
        print("=" * 50)

def show_menu():
    """Отображает меню в красивом формате"""
    if RICH_AVAILABLE:
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("№", style="cyan", width=4)
        table.add_column("Действие", style="green")
        table.add_column("Описание", style="white")
        
        table.add_row("1", "Ввести имя", "Добавить запись в историю")
        table.add_row("2", "Показать историю", "Просмотреть все входы")
        table.add_row("3", "Настройки", "Изменить параметры")
        table.add_row("4", "О программе", "Информация о версии")
        table.add_row("5", "Выход", "Завершить работу")
        
        console.print(table)
    else:
        print("\n--- МЕНЮ ---")
        print("1. Ввести имя")
        print("2. Показать историю")
        print("3. Настройки")
        print("4. О программе")
        print("5. Выход")

def show_about():
    """Показывает информацию о программе"""
    if RICH_AVAILABLE:
        console.print(Panel(
            f"[bold]Версия:[/bold] {VERSION}\n"
            f"[bold]Автор:[/bold] {AUTHOR}\n"
            f"[bold]Rich:[/bold] {'✅ Доступен' if RICH_AVAILABLE else '❌ Не доступен'}\n"
            f"[bold]Дата сборки:[/bold] {get_timestamp()}",
            title="ℹ️ О программе",
            border_style="blue"
        ))
    else:
        print(f"\n--- О ПРОГРАММЕ ---")
        print(f"Версия: {VERSION}")
        print(f"Автор: {AUTHOR}")
        print(f"Rich: {'Доступен' if RICH_AVAILABLE else 'Не доступен'}")

def main():
    """Главная функция приложения"""
    config = load_config()
    
    print_header()
    
    while True:
        show_menu()
        
        if RICH_AVAILABLE:
            choice = Prompt.ask("Выберите действие", choices=["1", "2", "3", "4", "5"])
        else:
            choice = input("Выберите действие (1-5): ")
        
        if choice == "1":
            if RICH_AVAILABLE:
                name = Prompt.ask("Введите ваше имя")
            else:
                name = input("Введите ваше имя: ")
            
            if validate_input(name):
                timestamp = get_timestamp()
                result = format_output(f"Привет, {name}!")
                
                if RICH_AVAILABLE:
                    console.print(f"[green]{result}[/green]")
                    console.print(f"[dim]Время входа: {timestamp}[/dim]")
                else:
                    print(result)
                    print(f"Время входа: {timestamp}")
                
                # Сохраняем в историю
                with open("history.log", "a") as f:
                    f.write(f"{timestamp}: {name}\n")
                
                if RICH_AVAILABLE:
                    console.print("✅ [green]Записано в историю[/green]")
                else:
                    print("✅ Записано в историю")
            else:
                if RICH_AVAILABLE:
                    console.print("❌ [red]Ошибка: имя не может быть пустым[/red]")
                else:
                    print("❌ Ошибка: имя не может быть пустым")
        
        elif choice == "2":
            if os.path.exists("history.log"):
                if RICH_AVAILABLE:
                    console.print("\n[bold cyan]--- ИСТОРИЯ ВХОДОВ ---[/bold cyan]")
                    with open("history.log", "r") as f:
                        for line in f:
                            console.print(f"  [yellow]•[/yellow] {line.strip()}")
                else:
                    print("\n--- ИСТОРИЯ ВХОДОВ ---")
                    with open("history.log", "r") as f:
                        print(f.read())
            else:
                if RICH_AVAILABLE:
                    console.print("[yellow]История пока пуста[/yellow]")
                else:
                    print("История пока пуста")
        
        elif choice == "3":
            print("\n--- НАСТРОЙКИ ---")
            if RICH_AVAILABLE:
                console.print(f"[dim]Текущая тема: {config.get('theme')}[/dim]")
                console.print(f"[dim]Текущий язык: {config.get('language')}[/dim]")
            
            new_theme = input(f"Тема (light/dark) [{config.get('theme')}]: ")
            new_lang = input(f"Язык (ru/en) [{config.get('language')}]: ")
            
            if new_theme:
                config['theme'] = new_theme
            if new_lang:
                config['language'] = new_lang
            
            save_config(config)
            
            if RICH_AVAILABLE:
                console.print("✅ [green]Настройки сохранены[/green]")
            else:
                print("✅ Настройки сохранены")
        
        elif choice == "4":
            show_about()
        
        elif choice == "5":
            if RICH_AVAILABLE:
                console.print("\n👋 [bold cyan]До свидания![/bold cyan]")
            else:
                print("\n👋 До свидания!")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        if RICH_AVAILABLE:
            console.print("\n\n👋 [yellow]Программа прервана пользователем[/yellow]")
        else:
            print("\n\n👋 Программа прервана пользователем")
        sys.exit(0)
    except Exception as e:
        if RICH_AVAILABLE:
            console.print(f"❌ [red]Произошла ошибка: {e}[/red]")
        else:
            print(f"❌ Произошла ошибка: {e}")
        sys.exit(1)
