import random


def down_heap(li, k, end):
  # a[i] <= a[2i + 1]
  # a[i] <= a[2i + 2]
  new_elem = li[k]
  while 2 * k + 1 < end:
    child = 2 * k + 1  # left
    # max child
    if child + 1 < end and li[child] < li[child + 1]:
      child += 1
    if new_elem >= li[child]:
      break
    li[k] = li[child]
    k = child
  li[k] = new_elem


def heap_sort(li):
  size = len(li)
  # max-heap
  for i in range(size // 2 - 1, -1, -1):
    down_heap(li, i, size)
  # max -> end
  for i in range(size - 1, 0, -1):
    li[0], li[i] = li[i], li[0]
    down_heap(li, 0, i)
  return li


def help():
  print('Взаємодія з масивами')
  print('1. Задати значення (вручну) елементів масиву a')
  print('2. Згенерувати псевдовипадково масив a з n елементів')
  print('3. Вивести масив a')
  print()
  print('Конфігурація генерації')
  print('4. Задати min_value')
  print('5. Задати max_value')
  print()
  print('help')
  print('6. Вивести це повідомлення')
  print()
  print('Функція')
  print('7. heap_sort')
  print()
  print('Перевірка сортування')
  print('8. is_sorted')


def main():
  timer_enabled = False
  a = []
  min_value = 1
  max_value = 256
  print('Лабораторна робота № 9')
  print('Пірамідальне сортування - інтерфейс користувача')
  print('Натисніть Ctrl + C, щоб вийти з програми')
  print()
  help()
  while True:
    try:
      cmd = int(input('> '))
      if cmd == 1:
        a = [int(i) for i in input('масив a ').split()]
      elif cmd == 2:
        a = [random.randint(min_value, max_value) for i in range(int(input('n ')))]
      elif cmd == 3:
        print(a)
      elif cmd == 4:
        min_value = int(input('min_value '))
      elif cmd == 5:
        max_value = int(input('max_value '))
      elif cmd == 6:
        help()
      elif cmd == 7:
        heap_sort(a)
      elif cmd == 8:
        print(min([a[i - 1] <= a[i] for i in range(1, len(a))]))
    # timer
    except KeyboardInterrupt: exit()
    except Exception as e: print(e)
main()
