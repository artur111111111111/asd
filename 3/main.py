class List:
  def __init__(self):
    self.list = []
  def add(self, x):
    self.list += [x]
  def insert(self, x, p):
    self.list[p] = x
  def locate(self, x):
    return self.list.index(x)
  def retrieve(self, p):
    return self.list[p]
  def delete(self, p):
    self.list = [self.list[i] for i in range(len(self.list)) if i != p]
  def next(self, p):
    return self.list[p + 1]
  def previous(self, p):
    return self.list[p - 1]
  def makenull(self):
    self.list = []
  def first(self):
    return self.list[0]
  def printlist(self):
    print(''.join(str(i) + ', ' for i in self.list).strip(', '))
  def insert2(self, p, x):
    self.list.insert(p, x)


class Stack:
  def __init__(self):
    self.stack = []
  def makenull(self):
    self.stack = []
  def top(self):
    return self.stack[0]
  def pop(self):
    self.stack = self.stack[1:]
  def push(self, x):
    self.stack = [x] + self.stack
  def empty(self):
    return not len(self.stack)
  def generate_random(self, x, min_random_range = 0, max_random_range = 100):
    self.stack = [random.randint(min_random_range, max_random_range) for i in range(x)]
  def print(self):
    print(''.join(str(i) + ', ' for i in self.stack).strip(', '))
  def це_паліндром(self):
    return self.stack == self.stack[::-1]


def main():
  print('ADT linear list and ADT stack')
  x = List()
  n = 0
  while n < 1:
    try:
      print('Кількість елементів n у списку')
      n = int(input('n '))
      x.generate_random(n)
      x.printlist()
    except: pass
  y = stack()
  print('Взаємодія зі списком')
  print('1. add - додати елемент х')
  print('2. insert - вставити елемент х у позицію р') # insert2
  print('3. locate - індекс елемента х')
  print('4. retrieve - значення елементу за індексом р')
  print('5. delete - видалити елемент за індексом р')
  print('6. next - значення елементу з індексом р + 1')
  print('7. previous - значення елементу з індексом р - 1')
  print('8. makenull - зробити список порожнім')
  print('9. first - повернути перший елемент списку')
  print('10. printlist - вивести список')
  print('11. generate_random - згенерувати список з х елементів')
  print()
  print('Взаємодія зі стеком')
  print('12. makenull - робить стек пустим')
  print('13. top - повертає останній доданий у стек елемент')
  print('14. pop - видаляє останній доданий у стек елемент')
  print('15. push - додає елемент х у стек')
  print('16. empty - повертає True, якщо стек пустий та False в іншому випадку')
  print('17. generate_random - згенерувати список з х елементів')
  print('18. print - вивести стек')
  print('19. це_палiндром - перевірка, чи є значення у стеку паліндромом')
  while True:
    try:
      cmd = int(input('> '))
      if cmd == 1:
        x.add(int(input('x ')))
      elif cmd == 2:
        x.insert2(int(input('x ')), int(input('p ')))
      elif cmd == 3:
        print(x.locate(int(input('x '))))
      elif cmd == 4:
        print(x.retrieve(int(input('p '))))
      elif cmd == 5:
        x.delete(int(input('p ')))
      elif cmd == 6:
        print(x.next(int(input('p '))))
      elif cmd == 7:
        print(x.previous(int(input('p '))))
      elif cmd == 8:
        x.makenull()
      elif cmd == 9:
        print(x.first())
      elif cmd == 10:
        x.printlist()
      elif cmd == 11:
        x.generate_random(int(input('x ')))
      elif cmd == 12:
        y.makenull()
      elif cmd == 13:
        print(y.top())
      elif cmd == 14:
        y.pop()
      elif cmd == 15:
        y.push(int(input('x ')))
      elif cmd == 16:
        print(y.empty())
      elif cmd == 17:
        y.generate_random(int(input('x ')))
      elif cmd == 18:
        y.print()
      elif cmd == 19:
        print(y.це_паліндром())
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
