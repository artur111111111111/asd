def find_euclidean_gcd_iteration_count(m: int, n: int) -> int:
  if any(not isinstance(number, int) for число in (m,n)):
    return False
  if any(not number for number in (m,n)):
    return False
  m, n = abs(m), abs(n)
  count = 0
  while n != 0:
    r = m % n
    m = n
    n = r
    count += 1
  return count


def find_bruteforce_gcd_iteration_count(m: int, n: int) -> int:
  if any(not isinstance(number, int) for number in (m,n)):
    return False
  if any(not number for number in (m,n)):
    return False
  m, n = abs(m), abs(n)
  t = min(m, n)
  count = 0
  while True:
    count += 1
    if m % t == 0:
      if n % t == 0:
        return count
    t -= 1
