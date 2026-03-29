import time
import random
import sys


def load_words(filename) -> dict[str, str]:
    try:
        with open(filename, "r", encoding='utf-8') as file:
            words = file.readlines()
            dictionary = [word.strip().split(',')
                          for word in words if len(word.split(',')) == 2]
            return {key.strip(): value.strip() for key, value in dictionary}
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден")
        exit(1)


def save_words(filename, words: dict[str, str]) -> None:
    with open(filename, "w", encoding='utf-8') as output:
        for key, value in words.items():
            output.write(f'{key}, {value}\n')
    print(f'Было сохранено {len(words)} слов в файл {filename}')


def show_all_words(words: dict[str, str]) -> None:
    print(str.join('; ', (f'{key} - {value}' for key, value in words.items())))


def add_words(words: dict[str, str]) -> None:
    print('Для завершения ввода нужно ввести служебное слово — СТОП')
    while True:
        key = input('Введите слово: ')
        if key.upper().strip() == 'СТОП':
            break
        value = input('Введите перевод: ')
        if value.upper().strip() == 'СТОП':
            break
        words[key] = value


def start_game(words: dict[str, str]) -> None:
    if len(words) == 0:
        print("Словарь пуст! Игра невозможна.")
        exit(1)
    print('Чтобы закончить, введите СТОП')
    score = 0
    level = 0
    key_words = list(words.keys())
    random.shuffle(key_words)
    start_game_time = time.time()
    for key in key_words:
        game_over, result, timer = ask_and_check(key, words[key])
        level += 1
        if game_over:
            break
        elif result:
            print(f'Верно! Время на ответ: {timer} секунд')
            score += 1
        else:
            print(f'Неправильно, правильный ответ: {words[key]} '
                  f'(Время на ответ: {timer} секунд)')
    total_time = round(time.time() - start_game_time, 2)
    average_time = round(total_time / level, 2)

    print(f'''Спасибо за игру!
Ваш итоговый счёт: {score}
Время игры: {total_time} секунд (среднее время: {average_time} сек.)''')


def ask_and_check(word: str, correct: str) -> tuple[bool, bool, float]:
    print(f'Ваше слово: {word}')
    start_step_time = time.time()
    value = input('Ваш перевод: ').strip()
    end_step_time = time.time()
    if value.upper().strip() == 'СТОП':
        return True, False, 0.0
    answer_time = round(end_step_time - start_step_time, 2)
    if value.upper().strip() == correct.upper().strip():
        return False, True, answer_time
    else:
        return False, False, answer_time


def train_until_mistake(words: dict[str, str]) -> None:
    if len(words) == 0:
        print("Словарь пуст! Игра невозможна.")
        exit(1)
    print('Режим: Игра до первой ошибки! Чтобы выйти вручную, введите СТОП')
    score = 0
    while True:
        key_words = list(words.keys())
        random.shuffle(key_words)
        start_game_time = time.time()
        for key in key_words:
            game_over, result, timer = ask_and_check(key, words[key])
            total_time = round(time.time() - start_game_time, 2)
            if game_over:
                print('Выход из режима по запросу пользователя.')
                print_statistics(score, total_time)
                return
            elif result:
                score += 1
                print(f'Верно! Всего очков: {score} (ответ за {timer} секунд)')
            else:
                print(f'Ошибка! Неверно. Правильный ответ: {words[key]}')
                print_statistics(score, total_time)
                return


def print_statistics(score: int, total_time: float) -> None:
    if score > 0:
        average_time = round(total_time / score, 2)
        print(f'''Ваш итоговый счёт: {score}
Время игры: {total_time} секунд (среднее время: {average_time} сек.)''')
    else:
        print(f'''Ваш итоговый счёт: {score}
Время игры: 0.00 секунд (среднее время: —)''')


def main_menu():
    file_name = 'words.txt'
    words = load_words(file_name)
    print(f'Было загружено {len(words)} слов из файла {file_name}')
    while True:
        step_menu = input('''
Меню:
    1. Начать игру
    2. Добавить слова
    3. Тренировка до первой ошибки
    4. Вывод всех слов
    5. Выход
''').strip()
        if step_menu == '1':
            print('Пункт меню: 1')
            start_game(words)
        elif step_menu == '2':
            print('Пункт меню: 2')
            add_words(words)
        elif step_menu == '3':
            print('Пункт меню: 3')
            train_until_mistake(words)
        elif step_menu == '4':
            print('Пункт меню: 4')
            show_all_words(words)
        elif step_menu == '5':
            print('Пункт меню: 5')
            save_words(file_name, words)
            sys.exit(0)
        else:
            print('Неизвестный пункт меню')


main_menu()