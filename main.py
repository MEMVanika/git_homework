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
            if arr is None:
                print("Массив не создан!")
                continue
            while True:
                print("\nФункции:")
                print("а. Произведение ниже главной диагонали ")
                print("б. Строки, где есть элемент 10 ")
                print("в. Поменять первую и последнюю строки ")
                print("г. Строка с максимальной суммой ")
                print("д. Мин среди макс по строкам ")
                print("е. Назад. В главное меню")

                f_choice = input("Пункт: ").lower()
                if f_choice == "назад":
                    break
                elif f_choice == "а":
                    prod = 1
                    has = False
                    for i in range(rows):
                        for j in range(cols):
                            if i > j:
                                prod *= arr[i][j]
                                has = True
                    print(f"Произведение ниже диагонали: {prod}" if has else "Нет элементов ниже диагонали")
                elif f_choice == "б":
                    lines = []
                    for i in range(rows):
                        if 10 in arr[i]:
                            lines.append(i + 1)
                    print(f"Номера строк с числом 10: {lines}")
                elif f_choice == "в":
                    if rows < 2:
                        print("Мало строк!")
                    else:
                        arr[[0, -1]] = arr[[-1, 0]]
                        print("Строки изменены!")
                elif f_choice == "г":
                    sums = []
                    for i in range(rows):
                        sums.append(sum(arr[i]))
                    max_val = max(sums)
                    max_idx = sums.index(max_val)
                    print(f"Строка с макс суммой: {max_idx + 1} (Сумма: {max_val})")
                elif f_choice == "д":
                    row_maxes = []
                    for i in range(rows):
                        row_maxes.append(max(arr[i]))
                    min_of_max = min(row_maxes)
                    print(f"Минимум среди максимумов: {min_of_max}")
                    for i in range(rows):
                        for j in range(cols):
                            if arr[i][j] == min_of_max:
                                print(f"Найдено в строке {i + 1}, столбце {j + 1}")
                elif f_choice == 'е':
                    break
        elif choice == "5":
            print("Выход из программы...")
            break
        else:
            print("Неверный пункт!")

if __name__ == "__main__":
    main()