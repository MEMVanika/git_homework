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
            if rows == 0 or cols == 0:
                print("Сначала введите размер в пункте 1!")
                continue
            print("Варианты: 1 - вручную, 2 - автоматически, 3 - назад")
            var = input("Выберите вариант: ")
            if var == "1":
                # Ручной ввод
                list_2d = []
                for i in range(rows):
                    row_list = []
                    for j in range(cols):
                        val = int(input(f"Введите элемент [{i}][{j}]: "))
                        row_list.append(val)
                    list_2d.append(row_list)
                arr = np.array(list_2d)
            elif var == "2":
                # Автоматический ввод от 0 до 100
                arr = np.random.randint(0, 101, size=(rows, cols))
                print("Массив создан автоматически.")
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