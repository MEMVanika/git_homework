import numpy as np
import random

def main():
    while True:
        print("\n--- МЕНЮ ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            # TODO: Тут будет ввод размера
            ...
        elif choice == "2":
            # TODO: Тут будет создание
            ...
        elif choice == "3":
            # TODO: Тут будет просмотр
            ...
        elif choice == "4":
            # TODO: Тут будет выполнение функций
            ...
        elif choice == "5":
            print("Выход из программы...")
            break
        else:
            print("Неверный пункт!")

if __name__ == "__main__":
    main()