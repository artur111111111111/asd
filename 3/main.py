import random


class List:
  def __init__(self):
    self.list = []
  def add(self, x):
    self.list += [x]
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
  def insert(self, p, x):
    self.list.insert(p, x)
  def generate_random(self, x, min_random_range = 0, max_random_range = 100):
    self.list = [random.randint(min_random_range, max_random_range) for i in range(x)]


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
  def is_palindrome(self):
    return self.stack == self.stack[::-1]


def main():
  print('ADT linear list and ADT stack')
  x = List()
  n = 0
  while n < 1:
    try:
      print('Enter the number of elements in the list (n)')
      n = int(input('n '))
      x.generate_random(n)
      x.printlist()
    except: pass
  y = Stack()
  print('Working with the list')
  print('1. add - add element х')
  print('2. insert - insert element х at position р') # insert2
  print('3. locate - find the index of element х')
  print('4. retrieve - get the value of the element at index р')
  print('5. delete - delete the element at index р')
  print('6. next - get the value of the element at index р + 1')
  print('7. previous - get the value of the element at index р - 1')
  print('8. makenull - make the list empty')
  print('9. first - return the first element of the list')
  print('10. printlist - display the list')
  print('11. generate_random - generate a list with x elements')
  print()
  print('Working with the stack')
  print('12. makenull - make the stack empty')
  print('13. top - return the most recently added element')
  print('14. pop - remove the most recently added element')
  print('15. push - add element x to the stack')
  print('16. empty - return True if the stack is empty, and False otherwise')
  print('17. generate_random - generate a stack with x elements')
  print('18. print - display the stack')
  print('19. is_palindrome - check whether the stack contents form a palindrome')
  while True:
    try:
      cmd = int(input('> '))
      if cmd == 1:
        x.add(int(input('x ')))
      elif cmd == 2:
        x.insert(int(input('x ')), int(input('p ')))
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
        print(y.is_palindrome())
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
