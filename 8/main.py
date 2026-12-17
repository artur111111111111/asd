from time import perf_counter
import random


def B(a, x):
  left = 0
  right = len(a) - 1
  while left <= right:
    middle = (left + right) // 2
    if a[middle] == x:
      return middle
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return -1


def merge_sort(a):
  def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
      if left[i] <= right[j]:
        result.append(left[i])
        i += 1
      else:
        result.append(right[j])
        j += 1
    while i < len(left):
      result.append(left[i])
      i += 1
    while j < len(right):
      result.append(right[j])
      j += 1
    return result
  if len(a) <= 1:
    return a
  middle = len(a) // 2
  left = merge_sort(a[:middle])
  right = merge_sort(a[middle:])
  return merge(left, right)


def intersect_conversion_binary_search(a, b):
  b = merge_sort(b)
  r = set()
  for i in a:
    if B(b, i) != -1:
      r.add(i)
  return r


def intersect_conversion_two_pointers(a, b):
  a = merge_sort(a)
  b = merge_sort(b)
  r = []
  i, j = 0, 0
  while i < len(a) and j < len(b):
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return r


def intersect_conversion_hash_table(a, b):
  b = set(b)
  r = set()
  for i in a:
    if i in b:
      r.add(i)
  return r


def intersect_bruteforce(a, b):
  r = set()
  for i in a:
    for j in b:
      if i == j:
        r.add(i)
        break
  return r


def intersect_conversion_binary_search_with_sorted(a, b):
  b = sorted(b)
  r = set()
  for i in a:
    if B(b, i) != -1:
      r.add(i)
  return r


def intersect_conversion_two_pointers_with_sorted(a, b):
  a = sorted(a)
  b = sorted(b)
  r = []
  i, j = 0, 0
  while i < len(a) and j < len(b):
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return r


def count_intersect_bruteforce(a, b):
  k = 0
  for i in a:
    for j in b:
      k += 1
      if i == j:
        break
  return k


def count_intersect_conversion_hash_table(a, b):
  b = set(b)
  k = 0
  for i in a:
    if i in b:
      k += 1
  return k


def count_intersect_conversion_two_pointers(a, b):
  a = merge_sort(a)
  b = merge_sort(b)
  r = []
  k = 0
  i, j = 0, 0
  while i < len(a) and j < len(b):
    k += 1
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return k


def count_B(a, x):
  left = 0
  right = len(a) - 1
  k = 0
  while left <= right:
    k += 1
    middle = (left + right) // 2
    if a[middle] == x:
      return [middle, k]
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return [-1, k]


def count_intersect_conversion_binary_search(a, b):
  b = merge_sort(b)
  r = set()
  k = 0
  k_binary = 0
  for i in a:
    k += 1
    res = count_B(b, i)
    k_binary += res[1]
    if res[0] != -1:
      r.add(i)
  return [k, k_binary]


def count_intersect_conversion_binary_search_with_sorted(a, b):
  b = sorted(b)
  r = set()
  k = 0
  k_binary = 0
  for i in a:
    k += 1
    res = count_B(b, i)
    k_binary += res[1]
    if res[0] != -1:
      r.add(i)
  return [k, k_binary]


def count_intersect_conversion_two_pointers_with_sorted(a, b):
  a = sorted(a)
  b = sorted(b)
  r = []
  k = 0
  i, j = 0, 0
  while i < len(a) and j < len(b):
    k += 1
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return k


def help():
  print('Взаємодія з масивами')
  print('1. Задати значення (вручну) елементів масиву a')
  print('2. Задати значення (вручну) елементів масиву b')
  print('3. Згенерувати псевдовипадково масиви a та b')
  print('4. Згенерувати псевдовипадково масив a з n елементів')
  print('5. Згенерувати псевдовипадково масив b з n елементів')
  print('6. Зберегти масив a у файл fname')
  print('7. Зберегти масив b у файл fname')
  print('8. Прочитати масив a з файлу file')
  print('9. Прочитати масив b з файлу file')
  print('10. Вивести масиви a та b')
  print()
  print('Конфігурація генерації та збереження файлів')
  print('11. Задати min_value')
  print('12. Задати max_value')
  print('13. Задати fname')
  print()
  print('Взаємодія з таймером')
  print('14. Переключити таймер')
  print()
  print('Функції')
  print('15. intersect_bruteforce')
  print('16. intersect_conversion_binary_search')
  print('17. intersect_conversion_two_pointers')
  print('18. intersect_conversion_hash_table')
  print('19. intersect_conversion_binary_search_with_sorted')
  print('20. intersect_conversion_two_pointers_with_sorted')
  print()
  print('Функції з лічильником')
  print('21. intersect_bruteforce')
  print('22. intersect_conversion_binary_search')
  print('23. intersect_conversion_two_pointers')
  print('24. intersect_conversion_hash_table')
  print('25. intersect_conversion_binary_search_with_sorted')
  print('26. intersect_conversion_two_pointers_with_sorted')
  print()
  print('Конфігурація псевдовипадкового генератору')
  print('27. Задати seed')
  print()
  print('help')
  print('28. Вивести це повідомлення')


def main():
  timer_enabled = False
  a = []
  b = []
  min_value = 1
  max_value = 256
  fname = 'test.txt'
  print('Лабораторна робота № 8')
  print('Попереднє сортування - інтерфейс користувача')
  print('Натисніть Ctrl + C, щоб вийти з програми')
  print()
  help()
  while True:
    try:
      cmd = int(input('> '))
      # timer
      if cmd == 14:
        timer_enabled = not timer_enabled
      if timer_enabled:
        begin = perf_counter()
      # Взаємодія з масивами
      if cmd == 1:
        a = [int(i) for i in input('елементи a ').split()]
      elif cmd == 2:
        b = [int(i) for i in input('елементи b ').split()]
      elif cmd == 3:
        a, b = [[random.randint(min_value, max_value) for i in range(int(input(f"розмір {['a', 'b'][j]} ")))] for j in range(2)]
      elif cmd == 4:
        a = [random.randint(min_value, max_value) for i in range(int(input('n ')))]
      elif cmd == 5:
        b = [random.randint(min_value, max_value) for i in range(int(input('n ')))]
      elif cmd == 6:
        with open(fname, 'w') as temp_file:
          temp_file.write(''.join(str(i) + ' ' for i in a).strip())
      elif cmd == 7:
        with open(fname, 'w') as temp_file:
          temp_file.write(''.join(str(i) + ' ' for i in b).strip())
      elif cmd == 8:
        with open(input('file '), 'r') as temp_file:
          a = [int(i) for i in temp_file.read().split()]
      elif cmd == 9:
        with open(input('file '), 'r') as temp_file:
          b = [int(i) for i in temp_file.read().split()]
      elif cmd == 10:
        print('a', a)
        print('b', b)
      # Конфігурація генерації та збереження файлів
      elif cmd == 11:
        min_value = int(input('min_value '))
      elif cmd == 12:
        max_value = int(input('max_value '))
      elif cmd == 13:
        fname = input('fname ')
      # Функції
      elif cmd == 15:
        print(intersect_bruteforce(a, b))
      elif cmd == 16:
        print(intersect_conversion_binary_search(a, b))
      elif cmd == 17:
        print(intersect_conversion_two_pointers(a, b))
      elif cmd == 18:
        print(intersect_conversion_hash_table(a, b))
      elif cmd == 19:
        print(intersect_conversion_binary_search_with_sorted(a, b))
      elif cmd == 20:
        print(intersect_conversion_two_pointers_with_sorted(a, b))
      # Функції з лічильником
      elif cmd == 21:
        print(count_intersect_bruteforce(a, b))
      elif cmd == 22:
        print(count_intersect_conversion_binary_search(a, b))
      elif cmd == 23:
        print(count_intersect_conversion_two_pointers(a, b))
      elif cmd == 24:
        print(count_intersect_conversion_hash_table(a, b))
      elif cmd == 25:
        print(count_intersect_conversion_binary_search_with_sorted(a, b))
      elif cmd == 26:
        print(count_intersect_conversion_two_pointers_with_sorted(a, b))
      # Конфігурація псевдовипадкового генератору
      elif cmd == 27:
        random.seed(input('seed '))
      # help
      elif cmd == 28:
        help()
      # timer
      if timer_enabled:
        print(perf_counter() - begin)
    except KeyboardInterrupt: exit()
    except Exception as e: print(e)
main()
