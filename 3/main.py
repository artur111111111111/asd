class список:
  def __init__(self):
    self.список = []
  def add(self, x):
    self.список += [x]
  def insert(self, x, p):
    self.список[p] = x
  def locate(self, x):
    return self.список.index(x)
  def retrieve(self, p):
    return self.список[p]
  def delete(self, p):
    self.список = [self.список[i] for i in range(len(self.список)) if i != p]
  def next(self, p):
    return self.список[p + 1]
  def previous(self, p):
    return self.список[p - 1]
  def makenull(self):
    self.список = []
  def first(self):
    return self.список[0]
  def printlist(self):
    print(''.join(str(i) + ', ' for i in self.список).strip(', '))
  def insert2(self, p, x):
    self.список.insert(p, x)


class стек:
  def __init__(self):
    self.стек = []
  def makenull(self):
    self.стек = []
  def top(self):
    return self.стек[0]
  def pop(self):
    self.стек = self.стек[1:]
  def push(self, x):
    self.стек = [x] + self.стек
  def empty(self):
    return not len(self.стек)
  def generate_random(self, x, мінімум = 0, максимум = 100):
    self.стек = [random.randint(мінімум, максимум) for i in range(x)]
  def print(self):
    print(''.join(str(i) + ', ' for i in self.стек).strip(', '))
  def це_паліндром(self):
    return self.стек == self.стек[::-1]


def main():
  print('АТД лінійний список та АТД стек')
  x = список()
  n = 0
  while n < 1:
    try:
      print('Кількість елементів n у списку')
      n = int(input('n '))
      x.generate_random(n)
      x.printlist()
    except: pass
  y = стек()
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
