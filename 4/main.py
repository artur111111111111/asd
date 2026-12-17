import random


def S(a, x):
  for i in range(len(a)):
    if a[i] == x:
      return i
  return -1


def Q(a, x):
  a += [x]
  i = 0
  while a[i] != x:
    i += 1
  a.pop()
  return -1 if i == len(a) else i


def main():
  a = []
  min_value = 0
  max_value = 256
  print('Лабораторна робота No4. Послідовний пошук')
  print('алгоритм Q - швидкий послідовний пошук')
  print('алгоритм S - послідовний пошук')
  print('В цій реалізації повертають індекс -1, якщо елемент не знайдено у масиві')
  print('1. згенерувати список х елементів з псевдовипадкових значень у діапазоні min_value..max_value')
  print('2. задати min_value')
  print('3. задати max_value')
  print('4. вивести список')
  print('5. вивести елемент на позиції р')
  print('6. пошук алгоритмом Q елементу зі значенням х')
  print('7. пошук алгоритмом S елементу зі значенням х')
  while True:
    try:
      n = int(input('> '))
      if n == 1:
        a = [random.randint(min_value, max_value) for i in range(int(input('x ')))]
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
        print(S(a, int(input('x '))))
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print()
main()
