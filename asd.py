class asd:
  def find_GCD_bruteforce(m: int, n: int) -> int:
    if any(not isinstance(number, int) for number in (m,n)):
      return False
    if any(not number for number in (m,n)):
      return False
    m, n = abs(m), abs(n)
    t = min(m, n)
    while True:
      if m % t == 0:
        if n % t == 0:
          return t
      t -= 1

  def find_GCD_Euclidean(m: int, n: int) -> int:
    if any(not isinstance(number, int) for number in (m,n)):
      return False
    if any(not number for number in (m,n)):
      return False
    m, n = abs(m), abs(n)
    while n != 0:
      r = m % n
      m = n
      n = r
    return m

  def solve_towers_of_hanoi(number_of_disks, hanoi_towers, source_tower, target_tower, auxiliary_tower):
    if number_of_disks:
      # move n - 1 disks from the source peg to the auxiliary peg
      solve_towers_of_hanoi(number_of_disks - 1, hanoi_towers, source_tower, auxiliary_tower, target_tower)
      # move the largest disk from the source peg to the target peg
      disk = hanoi_towers[source_tower].pop()
      hanoi_towers[target_tower].append(disk)
      print(f"Move disk {disk} from peg {source_tower} to peg {target_tower}")
      # move n - 1 disks from the auxiliary peg to the target peg
      solve_towers_of_hanoi(number_of_disks - 1, hanoi_towers, auxiliary_tower, target_tower, source_tower)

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

  def S(a, x):
    i = 0
    while a[i] != x:
      i += 1
      if i > len(a):
        break
    return -1 if i == len(a) else i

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
    left = asd.merge_sort(a[:middle])
    right = asd.merge_sort(a[middle:])
    return merge(left, right)

  def insertion_sort(a):
    for i in range(1, len(a)):
      v = a[i]
      j = i - 1
      while j >= 0 and a[j] > v:
        a[j + 1] = a[j]
        j -= 1
      a[j + 1] = v
    return a

  def intersect_conversion_binary_search(a, b):
    b = asd.merge_sort(b)
    r = set()
    for i in a:
      if asd.B(b, i) != -1:
        r.add(i)
    return r


  def intersect_conversion_two_pointers(a, b):
    a = asd.merge_sort(a)
    b = asd.merge_sort(b)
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
      if asd.B(b, i) != -1:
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
      asd.down_heap(li, i, size)
    # max -> end
    for i in range(size - 1, 0, -1):
      li[0], li[i] = li[i], li[0]
      asd.down_heap(li, 0, i)
    return li

  def Q(a):
    if len(a) <= 1:
      return a
    return asd.Q([n for n in a if n < a[0]]) + [n for n in a if n == a[0]] + asd.Q([n for n in a if n > a[0]])
