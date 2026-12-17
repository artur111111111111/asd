import random


def Q(a, x):
  a += [x]
  i = 0
  while a[i] != x:
    i += 1
  a.pop()
  return -1 if i == len(a) else i


def B(a, x):
  left = 0
  right = len(a) - 1
  while left <= right:
    middle = (left + right) // 2
    if a[middle] == x:
      if middle == 0 or middle != 0 and a[middle - 1] != x:
        return middle
      right = middle - 1
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return -1


def main():
  a = []
  min_value = 0
  max_value = 256
  print('Лабораторна робота No5. Бінарний пошук')
  print('алгоритм Q - швидкий послідовний пошук')
  print('алгоритм B - бінарний пошук')
  print('В цій реалізації повертають індекс -1, якщо елемент не знайдено у масиві')
  print('1. згенерувати список х елементів з псевдовипадкових значень у діапазоні min_value..max_value')
  print('2. задати min_value')
  print('3. задати max_value')
  print('4. вивести список')
  print('5. вивести елемент на позиції р')
  print('6. пошук алгоритмом Q елементу зі значенням х')
  print('7. пошук алгоритмом B елементу зі значенням х')
  while True:
    try:
      n = int(input('> '))
      if n == 1:
        a = [random.randint(min_value, max_value) for i in range(int(input('x ')))]
        a.sort()
      elif n == 2:
        min_value = int(input('min_value '))
      elif n == 3:
        max_value = int(input('max_value '))
      elif n == 4:
        print(''.join(str(i) + ', ' for i in a).strip(', '))
      elif n == 5:
        print(a[int(input('p '))])
      elif n == 6:
        print(Q(a, int(input('x '))))
      elif n == 7:
        print(B(a, int(input('x '))))
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print()


if __name__ == '__main__':
  main()
