def знайти_НСД_методом_послдовного_перебору(m: int, n: int) -> int:
  if any(not isinstance(число, int) for число in (m,n)):
    return False
  if any(not число for число in (m,n)):
    return False
  m, n = abs(m), abs(n)
  t = min(m, n)
  while True:
    if m % t == 0:
      if n % t == 0:
        return t
    t -= 1
