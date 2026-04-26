# # 1
# # Створіть функцію, яка підраховує кількість цифр у числі

# def count_digits(n):
#     return len(str(abs(n)))

# n = int(input("Enter number: "))
# print(count_digits(n))

# # 2
# # Користувач вводить рядок, необхідно отримати кількість повторень кожного слова

# def word_count(s):
#     for ch in ',.':
#         s = s.replace(ch, '')
#     words = s.lower().split()
#     result = {}
#     for w in words:
#         result[w] = result.get(w, 0) + 1
#     return result

# s = input("Enter text: ")
# print(word_count(s))

# # 3
# # Відфільтрувати парні числа і вивести їх квадрати через map

# def even_squares(lst):
#     evens = list(filter(lambda x: x % 2 == 0, lst))
#     return list(map(lambda x: x**2, evens))

# lst = list(map(int, input("Enter numbers: ").split()))
# print(even_squares(lst))

# # 4
# # Словник студентів і оцінок: середній бал + студент з максимальною оцінкою

# def student_stats(data):
#     averages = {}
#     max_student = None
#     max_avg = float('-inf')

#     for student, grades in data.items():
#         if not grades:
#             avg = 0
#         else:
#             avg = sum(grades) / len(grades)
#         averages[student] = avg

#         if avg > max_avg:
#             max_avg = avg
#             max_student = student

#     return averages, max_student
# data = {
#     "Alice": [5, 4, 5, 4],
#     "Alina": [3, 4, 0, 2],
#     "Bob": [3, 4, 2],
#     "John": [5, 5, 5],
#     "BrakingTest": []
# }
# print(student_stats(data))

# # 5
# # Повернути словник частоти символів

# def char_count(s):
#     result = {}
#     for ch in s:
#         result[ch] = result.get(ch, 0) + 1
#     return result

# s = input("Enter string: ")

# if s == "":
#     print("Empty string")
# else:
#     print(char_count(s))

# # 6
# # Повернути лише числа з кортежу

# def only_numbers(tpl):
#     return tuple(
#         x for x in tpl
#         if isinstance(x, (int, float)) and not isinstance(x, bool)
#     )

# # === TEST CASE ===

# # Что тестируем:
# # 1. int →ы должен остаться
# # 2. float → должен остаться
# # 3. string → должен удалиться
# # 4. bool → должен удалиться (особый случай!)
# # 5. mixed types → корректная фильтрация

# test_tuple = (1, 2.5, "hello", True, False, 10, "123", 3.14)

# print("Input:", test_tuple)

# result = only_numbers(test_tuple)

# print("Output:", result)

# # 7
# # Сортування рядків за довжиною

# def sort_by_length(lst):
#     return sorted(lst, key=lambda x: len(x))

# lst = input("Enter words: ").split()
# if not lst:
#     print("Empty list")
# else:
#     print(sort_by_length(lst))

# # 8
# # Сортування співробітників за зарплатою

# def sort_employees(data):
#     return sorted(data, key=lambda x: x['salary'])

# employees = [
#     {"name": "A", "salary": 300},
#     {"name": "B", "salary": 100},
#     {"name": "C", "salary": 200},
#     {"name": "D", "salary": 400},
#     {"name": "E", "salary": 350}
# ]
# print(sort_employees(employees))

# # 9
# # Лямбда: максимум з двох чисел

# max_two = lambda a, b: a if a > b else b

# a = input("Enter first character: ")[0]
# b = input("Enter second character: ")[0]
# if a == b:
#     print("The characters are the same")
# else:
#     print(max_two(a, b))

# # 10
# # Напишіть функцію, яка знаходить усі унікальні елементи в списку і повертає їх у вигляді множини.

# def unique_elements(lst):
#     return set(lst)

# lst = list(map(int, input("Enter numbers: ").split()))
# print(unique_elements(lst))

# # 11
# #  Створіть словник, де ключі — це числа від 1 до 10, а значення — їхні квадрати. Напишіть функцію, яка знаходить суму всіх значень у словнику
# def squares_dict():
#     d = {i: i**2 for i in range(1, 11)}
#     return sum(d.values())

# print(squares_dict())

# # 12
# # Напишіть функцію, яка приймає список чисел і повертає новий список, що містить лише ті числа, які більші за 10 і парні.

# def filter_numbers(lst):
#     return [x for x in lst if x > 10 and x % 2 == 0]

# lst = list(map(int, input("Enter numbers: ").split()))
# print(filter_numbers(lst))

# # 13
# #  Створіть кортеж із кількох чисел. Напишіть функцію, яка знаходить суму всіх чисел у кортежі.

# def sum_tuple(tpl):
#     return sum(tpl)

# tpl = tuple(map(int, input("Enter tuple numbers: ").split()))
# print(sum_tuple(tpl))

# # 14
# #  Напишіть лямбда-функцію, яка перевіряє, чи є число додатним

# is_positive = lambda x: x > 0

# x = int(input("Enter number(integers only): "))
# print(is_positive(x))

# # 15
# # Імена людей старших за заданий вік

# def older_than(data, age):
#     return [name for name, a in data.items() if a > age]

# people = {"Andrew": 20, "Bob": 30, "Elenna": 40}
# age = int(input("Enter age: "))
# print(older_than(people, age))

# # 16
# # Створіть кортеж із чисел і напишіть функцію, яка знаходить найбільше і найменше значення в кортежі

# def min_max(tpl):
#     return min(tpl), max(tpl)

# tpl = tuple(map(int, input("Enter tuple numbers: ").split()))
# if not tpl:
#     print("Empty tuple")
# else:
#     print(min_max(tpl))

# # 17
# # Числа, що діляться на 3

# def divisible_by_3(lst):
#     return list(filter(lambda x: x % 3 == 0, lst))

# lst = list(map(int, input("Enter numbers(only integers): ").split()))
# if not lst:
#     print("Empty list")
# else:
#     print(divisible_by_3(lst))

# # 18
# # Напишіть функцію, яка перетворює рядок у список кортежів, де кожен кортеж містить символ і його індекс у рядку.

# def char_index(s):
#     return [(ch, i+1) for i, ch in enumerate(s)]

# s = input("Enter string: ")
# if s == "":
#     print("Empty string")
# else:
#     print(char_index(s))

# # 19
# # Напишіть генератор, який буде генерувати числа, що діляться на 3 або 5, починаючи з 1 і до заданої межі

# def gen_numbers(n):
#     for i in range(1, n+1):
#         if i % 3 == 0 or i % 5 == 0:
#             yield i

# n = int(input("Enter limit: "))
# print(list(gen_numbers(n)))

# # 20
# # Напишіть замикання, яке дозволяє викликати передану функцію не більше ніж **n** разів. Після перевищення ліміту має повертатися помилка або повідомлення

# def limited_calls(func, n):
#     count = 0

#     def wrapper(*args, **kwargs):
#         nonlocal count

#         if count >= n:
#             return "Limit exceeded"

#         count += 1
#         return func(*args, **kwargs)

#     return wrapper

# def test_func(x):
#     return x * 2

# # === INPUT ===

# limit_input = input("Enter call limit: ").strip()
# value_input = input("Enter numbers (space-separated): ").strip()

# # === VALIDATION ===

# if not limit_input:
#     print("Error: limit is empty")
#     exit()

# if not value_input:
#     print("Error: no values provided")
#     exit()

# # === CONVERSION ===

# limit = int(limit_input)
# values = list(map(int, value_input.split()))

# # === WRAP FUNCTION ===

# f = limited_calls(test_func, limit)

# # === TEST ===

# for v in values:
#     print(f(v))

# # 21
# # Створіть замикання, яке приймає список чисел і повертає функцію, що перевіряє, чи належить число цьому списку

# def in_list(lst):
#     def check(x):
#         return x in lst
#     return check


# # === INPUT LIST (do-while imitation) ===
# while True:
#     raw = input("Enter numbers (space-separated): ").strip()

#     if raw:
#         try:
#             lst = list(map(int, raw.split()))
#             break
#         except ValueError:
#             print("Error: enter only integers")
#     else:
#         print("Error: empty input")


# check = in_list(lst)


# # === INPUT VALUE (do-while imitation) ===
# while True:
#     x_raw = input("Enter number to check: ").strip()

#     if x_raw:
#         try:
#             x = int(x_raw)
#             break
#         except ValueError:
#             print("Error: enter an integer")
#     else:
#         print("Error: empty input")


# print(check(x))

# # 22
# #  Напишіть замикання, яке приймає шаблон рядка і повертає функцію, що форматує рядок за цим шаблоном.

# def formatter(template):
#     def format_func(*args, **kwargs):
#         return template.format(*args, **kwargs)
#     return format_func

# template = input("Enter template (e.g. Hello {}): ")
# f = formatter(template)

# while True:
#     value = input("Enter value (or 'exit'): ")

#     if value == "exit":
#         break

#     print(f(value))
