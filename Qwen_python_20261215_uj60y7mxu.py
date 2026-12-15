import sys
import subprocess
import os

# --- 1. АВТОМАТИЧЕСКАЯ УСТАНОВКА COLORAMA ---
try:
    from colorama import init, Fore, Style
except ImportError:
    print("Библиотека 'colorama' не найдена. Начинаю установку...")
    try:
        # Используем тот же интерпретатор Python, который запускает скрипт
        subprocess.check_call([sys.executable, "-m", "pip", "install", "colorama"])
        print("Установка завершена успешно!\n")
        # Импортируем снова после установки
        from colorama import init, Fore, Style
    except Exception as e:
        print(f"Не удалось установить colorama автоматически: {e}")
        print("Пожалуйста, установите вручную командой: pip install colorama")
        exit()

# Инициализация colorama (важно для работы цветов в Windows)
init(autoreset=True)

# --- 2. НАСТРОЙКИ ЦВЕТОВ ---
# Фиолетовый цвет текста (MAGENTA - это пурпурный/фиолетовый)
PURPLE_TEXT = Fore.MAGENTA + Style.BRIGHT
RESET_COLOR = Style.RESET_ALL

def clear_screen():
    """Очищает консоль перед каждым ходом"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_board(board):
    """Печатает доску полностью фиолетовым цветом без фона"""
    
    # Функция-помощник для окраски строки
    def p(text):
        return f"{PURPLE_TEXT}{text}{RESET_COLOR}"

    print("\n")
    # Строка 1
    print(p(f" {board[0]} | {board[1]} | {board[2]} "))
    print(p("---+---+---"))
    # Строка 2
    print(p(f" {board[3]} | {board[4]} | {board[5]} "))
    print(p("---+---+---"))
    # Строка 3
    print(p(f" {board[6]} | {board[7]} | {board[8]} "))
    print("\n")

def check_win(player, board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # Строки
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # Столбцы
        (0, 4, 8), (2, 4, 6)             # Диагонали
    ]
    for a, b, c in wins:
        if board[a] == player and board[b] == player and board[c] == player:
            return True
    return False

def main():
    # ВАЖНОЕ ИСПРАВЛЕНИЕ ТВОЕГО КОДА:
    # В исходнике было board = ["1 ", ...]. Пробелы на конце ломали логику сравнения.
    # Теперь используем чистые символы.
    board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    current_player = "X"
    game_over = False
    
    while not game_over:
        clear_screen()
        print_board(board)
        
        try:
            # Подсказка игроку тоже фиолетовая
            prompt_text = f"Ход игрока {current_player} (выберите клетку 1-9): "
            move_input = input(f"{PURPLE_TEXT}{prompt_text}{RESET_COLOR}")
            
            # Преобразуем ввод в число
            move = int(move_input.strip()) - 1
            
            # Проверка границ (0-8 соответствует 1-9)
            if not 0 <= move <= 8:
                print(f"{Fore.RED}Ошибка! Номер должен быть от 1 до 9.{RESET_COLOR}")
                input("Нажмите Enter, чтобы продолжить...")
                continue
                
            # Проверка, занята ли клетка
            if board[move] in ["X", "O"]:
                print(f"{Fore.RED}Ошибка! Клетка уже занята.{RESET_COLOR}")
                input("Нажмите Enter, чтобы продолжить...")
                continue
                
        except ValueError:
            print(f"{Fore.RED}Ошибка! Пожалуйста, введите число.{RESET_COLOR}")
            input("Нажмите Enter, чтобы продолжить...")
            continue

        # Делаем ход
        board[move] = current_player
        
        # Проверяем победу
        if check_win(current_player, board):
            clear_screen()
            print_board(board)
            print(f"{PURPLE_TEXT}🎉 ПОБЕДИЛ ИГРОК {current_player}! 🎉{RESET_COLOR}")
            break
            
        # Проверяем ничью
        if all(cell in ["X", "O"] for cell in board):
            clear_screen()
            print_board(board)
            print(f"{Fore.YELLOW}🤝 НИЧЬЯ!{RESET_COLOR}")
            break
            
        # Смена игрока
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    main()