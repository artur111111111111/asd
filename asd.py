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
