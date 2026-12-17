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
