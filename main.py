import numpy as np
import random

def main():
    rows = 0
    cols = 0
    arr = None

    while True:
        print("\n--- МЕНЮ ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            rows = int(input("Введите число строк: "))
            cols = int(input("Введите число столбцов: "))
            print(f"Размер: {rows}x{cols}")
        elif choice == "2":
            # TODO: Тут будет создание массива
            ...
        elif choice == "3":
            if arr is None:
                print("Массив еще не создан!")
            else:
                print("Ваш массив:")
                print(arr)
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