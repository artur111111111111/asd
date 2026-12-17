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
