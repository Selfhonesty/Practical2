N = int(input("Скільки рядків ви хочете ввести? "))
for i in range(N):
    s = input("Введіть рядок №" + str(i + 1) + ": ")
    if len(s) % 2 != 0:
        print("Рядок має бути парної довжини!")
        continue
    middle1 = len(s) // 2 - 1
    middle2 = len(s) // 2
    new_s = s[:middle1] + s[middle1:middle2+1].upper() + s[middle2+1:]
    print("Результат:", new_s)