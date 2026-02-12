import os
from abc import ABC, abstractmethod

class Book:
    def __init__(self, book_title, book_author):
        self.title = book_title
        self.author = book_author
        self.is_free = True
    
    def __str__(self):
        info = f"{self.title} — {self.author}"
        return info

class Human(ABC):
    def __init__(self, full_name):
        self.full_name = full_name
    
    @abstractmethod
    def get_role_description(self):  # получить описание роли
        pass

class Reader(Human):
    def __init__(self, full_name):
        super().__init__(full_name)
        self.taken_books = []
    
    def get_role_description(self):  # получить описание роли
        count = len(self.taken_books)
        return f"Взято книг: {count}"
    
    def take_book_from_library(self, needed_book):  # взять книгу
        if needed_book.is_free:
            needed_book.is_free = False
            self.taken_books.append(needed_book.title)
            return True
        return False
    
    def return_book_to_library(self, book_name):  # вернуть книгу
        if book_name in self.taken_books:
            self.taken_books.remove(book_name)
            return True
        return False

class Librarian(Human):
    def __init__(self, full_name):
        super().__init__(full_name)
    
    def get_role_description(self):  # получить описание роли
        return "Сотрудник библиотеки"

class BookDepository:
    def __init__(self):
        self.__catalog = []
        self.__reader_base = {}
        self.__staff = set()
        self.__restore_information()  # восстановить информацию
    
    def create_book_entry(self, book_title, book_author):  # создать запись о книге
        exists = False
        for item in self.__catalog:
            if item.title == book_title:
                exists = True
                break
        if not exists:
            new_book = Book(book_title, book_author)
            self.__catalog.append(new_book)
            return True
        return False
    
    def delete_book_entry(self, book_title):  # удалить запись о книге
        target = None
        for item in self.__catalog:
            if item.title == book_title:
                target = item
                break
        if target and target.is_free:
            self.__catalog.remove(target)
            return True
        return False
    
    def find_book_in_catalog(self, book_title):  # найти книгу в каталоге
        for item in self.__catalog:
            if item.title == book_title:
                return item
        return None
    
    def get_free_books(self):  # получить свободные книги
        result = []
        for item in self.__catalog:
            if item.is_free:
                result.append(item)
        return result
    
    def get_full_catalog(self):  # получить полный каталог
        return self.__catalog
    
    def add_new_reader(self, reader_name):  # добавить нового читателя
        if reader_name not in self.__reader_base:
            self.__reader_base[reader_name] = Reader(reader_name)
            return True
        return False
    
    def get_reader(self, reader_name):  # получить читателя
        if reader_name in self.__reader_base:
            return self.__reader_base[reader_name]
        return None
    
    def get_all_readers(self):  # получить всех читателей
        return list(self.__reader_base.values())
    
    def add_librarian_to_staff(self, librarian_name):  # добавить библиотекаря в штат
        self.__staff.add(librarian_name)
    
    def check_librarian_rights(self, librarian_name):  # проверить права библиотекаря
        return librarian_name in self.__staff
    
    def __save_current_state(self):  # сохранить текущее состояние
        file_one = open('library_books.txt', 'w', encoding='utf-8')
        for book in self.__catalog:
            line = f"{book.title}|{book.author}|{book.is_free}\n"
            file_one.write(line)
        file_one.close()
        
        file_two = open('library_readers.txt', 'w', encoding='utf-8')
        for person in self.__reader_base.values():
            books_string = ','.join(person.taken_books)
            line = f"{person.full_name}|{books_string}\n"
            file_two.write(line)
        file_two.close()
        
        file_three = open('library_staff.txt', 'w', encoding='utf-8')
        for employee in self.__staff:
            file_three.write(f"{employee}\n")
        file_three.close()
    
    def __restore_information(self):  # восстановить информацию
        if os.path.exists('library_books.txt'):
            file_one = open('library_books.txt', 'r', encoding='utf-8')
            for row in file_one:
                parts = row.strip().split('|')
                if len(parts) == 3:
                    name, writer, status = parts
                    loaded_book = Book(name, writer)
                    if status == 'True':
                        loaded_book.is_free = True
                    else:
                        loaded_book.is_free = False
                    self.__catalog.append(loaded_book)
            file_one.close()
        
        if os.path.exists('library_readers.txt'):
            file_two = open('library_readers.txt', 'r', encoding='utf-8')
            for row in file_two:
                parts = row.strip().split('|')
                if len(parts) == 2:
                    person_name, borrowed = parts
                    restored_reader = Reader(person_name)
                    if borrowed:
                        restored_reader.taken_books = borrowed.split(',')
                    for book_name in restored_reader.taken_books:
                        needed_book = self.find_book_in_catalog(book_name)
                        if needed_book:
                            needed_book.is_free = False
                    self.__reader_base[person_name] = restored_reader
            file_two.close()
        
        if os.path.exists('library_staff.txt'):
            file_three = open('library_staff.txt', 'r', encoding='utf-8')
            for row in file_three:
                employee_name = row.strip()
                if employee_name:
                    self.__staff.add(employee_name)
            file_three.close()

my_library = BookDepository()

my_library.add_librarian_to_staff("admin")
my_library.add_librarian_to_staff("head_librarian")
my_library.add_librarian_to_staff("Иван Петрович")

program_active = True

while program_active:
    print("БИБЛИОТЕКА")
    print("1 Вход для сотрудника")
    print("2 Вход для читателя")
    print("3 Завершить работу")
    
    main_choice = input("Ваш выбор: ")
    
    if main_choice == '1':
        employee_name = input("Ваше имя: ")
        if my_library.check_librarian_rights(employee_name):
            current_employee = Librarian(employee_name)
            print(f"Добро пожаловать, {current_employee.full_name}")
            print(f"({current_employee.get_role_description()})")
            
            librarian_mode = True
            while librarian_mode:
                print("УПРАВЛЕНИЕ БИБЛИОТЕКОЙ")
                print("1 Добавить книгу")
                print("2 Удалить книгу")
                print("3 Зарегистрировать читателя")
                print("4 Список всех читателей")
                print("5 Каталог книг (все)")
                print("6 Вернуться в главное меню")
                
                librarian_choice = input("> ")
                
                if librarian_choice == '1':
                    new_title = input("Название книги: ")
                    new_author = input("Автор: ")
                    if my_library.create_book_entry(new_title, new_author):
                        print("Книга добавлена в каталог")
                    else:
                        print("Такая книга уже существует")
                
                elif librarian_choice == '2':
                    remove_title = input("Название книги для удаления: ")
                    if my_library.delete_book_entry(remove_title):
                        print("Книга удалена из каталога")
                    else:
                        print("Нельзя удалить (книга выдана или не найдена)")
                
                elif librarian_choice == '3':
                    new_reader_name = input("Имя нового читателя: ")
                    if my_library.add_new_reader(new_reader_name):
                        print("Читатель зарегистрирован")
                    else:
                        print("Такой читатель уже есть")
                
                elif librarian_choice == '4':
                    all_readers = my_library.get_all_readers()
                    if all_readers:
                        print("ЗАРЕГИСТРИРОВАННЫЕ ЧИТАТЕЛИ")
                        for person in all_readers:
                            print(f"• {person.full_name} ({person.get_role_description()})")
                    else:
                        print("В системе нет читателей")
                
                elif librarian_choice == '5':
                    full_list = my_library.get_full_catalog()
                    if full_list:
                        print("ПОЛНЫЙ КАТАЛОГ БИБЛИОТЕК")
                        position = 1
                        for publication in full_list:
                            if publication.is_free:
                                availability = "доступна"
                            else:
                                availability = "выдана"
                            print(f"{position}. {publication} — {availability}")
                            position += 1
                    else:
                        print("В библиотеке нет книг")
                
                elif librarian_choice == '6':
                    librarian_mode = False
                
                else:
                    print("Неверный пункт меню")
        else:
            print("Доступ запрещён. Вы не являетесь сотрудником")
    
    elif main_choice == '2':
        reader_name = input("Представьтесь, пожалуйста: ")
        current_reader = my_library.get_reader(reader_name)
        
        if current_reader is None:
            print("Вас нет в базе. Выполняем регистрацию...")
            my_library.add_new_reader(reader_name)
            current_reader = my_library.get_reader(reader_name)
            print(f"Читатель '{reader_name}' зарегистрирован")
        
        print(f"\nЗдравствуйте, {current_reader.full_name}")
        print(f"({current_reader.get_role_description()})")
        
        reader_mode = True
        while reader_mode:
            print("ЛИЧНЫЙ КАБИНЕТ ЧИТАТЕЛЯ")
            print("1 Посмотреть свободные книги")
            print("2 Взять книгу")
            print("3 Вернуть книгу")
            print("4 Мои книги")
            print("5 Выйти")
            
            reader_choice = input("> ")
            
            if reader_choice == '1':
                available_publications = my_library.get_free_books()  # получить свободные книги
                if available_publications:
                    print("\nКНИГИ В НАЛИЧИИ")
                    counter = 1
                    for item in available_publications:
                        print(f"{counter}. {item}")
                        counter += 1
                else:
                    print("Нет свободных книг")
            
            elif reader_choice == '2':
                requested_book = input("Введите точное название книги: ")
                found = my_library.find_book_in_catalog(requested_book)  # найти книгу в каталоге
                if found:
                    if current_reader.take_book_from_library(found):  # взять книгу
                        print("Книга выдана. Хорошего чтения!")
                    else:
                        print("Эта книга уже занята другим читателем")
                else:
                    print("Книга не найдена в каталоге")
            
            elif reader_choice == '3':
                if current_reader.taken_books:
                    print("Ваши книги:", ", ".join(current_reader.taken_books))
                    return_title = input("Какую книгу возвращаете? ")
                    if current_reader.return_book_to_library(return_title):  # вернуть книгу
                        returned_book = my_library.find_book_in_catalog(return_title)
                        if returned_book:
                            returned_book.is_free = True
                        print("Книга принята. Спасибо!")
                    else:
                        print("У вас нет такой книги")
                else:
                    print("У вас нет книг на руках")
            
            elif reader_choice == '4':
                if current_reader.taken_books:
                    print(" ВАШИ КНИГИ")
                    number = 1
                    for book_name in current_reader.taken_books:
                        print(f"{number}. {book_name}")
                        number += 1
                else:
                    print("Вы ещё не брали книги")
            
            elif reader_choice == '5':
                reader_mode = False
            
            else:
                print("Неверный пункт меню")
    
    elif main_choice == '3':
        my_library._BookDepository__save_current_state()  # сохранить текущее состояние
        print("Сохраняем данные...")
        print("Работа завершена. До свидания!")
        program_active = False
    
    else:
        print("Пожалуйста, выберите пункт 1, 2 или 3")