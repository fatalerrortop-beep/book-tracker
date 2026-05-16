import json
import os
from datetime import datetime

DATA_FILE = 'books.json'

def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_books(books):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(books, f, indent=4, ensure_ascii=False)

def validate_date(date_str):
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def add_book():
    books = load_books()
    print("\n=== Добавление новой книги ===")
    author = input("Автор: ").strip()
    title = input("Название: ").strip()
    for book in books:
        if book['author'].lower() == author.lower() and book['title'].lower() == title.lower():
            print("Такая книга уже существует!")
            return
    while True:
        try:
            rating = int(input("Оценка (1-5): ").strip())
            if 1 <= rating <= 5:
                break
            print("Оценка должна быть от 1 до 5!")
        except ValueError:
            print("Введите целое число!")
    while True:
        date = input("Дата прочтения (ГГГГ-ММ-ДД): ").strip()
        if validate_date(date):
            break
        print("Неверный формат даты!")
    books.append({
        "author": author,
        "title": title,
        "rating": rating,
        "date_read": date
    })
    save_books(books)
    print("Книга добавлена!")

def list_books():
    books = load_books()
    if not books:
        print("\nСписок книг пуст.")
        return
    print("\n=== Список прочитанных книг ===")
    print(f"{'№':<4} {'Автор':<20} {'Название':<30} {'Оценка':<8} {'Дата'}")
    print("-" * 80)
    for i, book in enumerate(books, 1):
        rating_str = "★" * book['rating']
        print(f"{i:<4} {book['author']:<20} {book['title']:<30} {rating_str:<8} {book['date_read']}")

def average_rating():
    books = load_books()
    if not books:
        print("\nНет книг для расчета.")
        return
    total = sum(book['rating'] for book in books)
    average = total / len(books)
    print(f"\nСредняя оценка: {average:.2f} из 5.0")
    print(f"Всего книг: {len(books)}")

def stats_by_author():
    books = load_books()
    if not books:
        print("\nНет книг для статистики.")
        return
    author_stats = {}
    for book in books:
        author = book['author']
        author_stats[author] = author_stats.get(author, 0) + 1
    print("\n=== Статистика по авторам ===")
    print(f"{'Автор':<25} {'Книг':<6}")
    print("-" * 35)
    for author, count in sorted(author_stats.items(), key=lambda x: x[1], reverse=True):
        print(f"{author:<25} {count:<6}")

def delete_book():
    books = load_books()
    if not books:
        print("\nНечего удалять.")
        return
    list_books()
    print("\n=== Удаление книги ===")
    print("1. Удалить по номеру")
    print("2. Удалить по автору и названию")
    choice = input("Выберите способ: ").strip()
    if choice == '1':
        try:
            index = int(input("Введите номер книги: ").strip()) - 1
            if 0 <= index < len(books):
                removed = books.pop(index)
                save_books(books)
                print(f"Книга '{removed['title']}' удалена!")
            else:
                print("Неверный номер!")
        except ValueError:
            print("Введите число!")
    elif choice == '2':
        author = input("Автор: ").strip()
        title = input("Название: ").strip()
        found = False
        for i, book in enumerate(books):
            if book['author'].lower() == author.lower() and book['title'].lower() == title.lower():
                removed = books.pop(i)
                save_books(books)
                print(f"Книга '{removed['title']}' удалена!")
                found = True
                break
        if not found:
            print("Книга не найдена!")
    else:
        print("Неверный выбор!")

def show_menu():
    print("\nМеню:")
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Показать среднюю оценку")
    print("4. Статистика по авторам")
    print("5. Удалить книгу")
    print("6. Выход")

def main():
    while True:
        show_menu()
        choice = input("Выберите пункт: ").strip()
        if choice == '1':
            add_book()
        elif choice == '2':
            list_books()
        elif choice == '3':
            average_rating()
        elif choice == '4':
            stats_by_author()
        elif choice == '5':
            delete_book()
        elif choice == '6':
            print("До свидания!")
            break
        else:
            print("Неверный ввод!")

if __name__ == '__main__':
    main()