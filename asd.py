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
