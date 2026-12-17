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
