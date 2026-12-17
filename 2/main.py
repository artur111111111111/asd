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


def main():
  print('Recursive algorithm Towers of Hanoi')
  print('Press Ctrl+C to exit')
  print('Enter the number of disks (integer > 0)')
  while True:
    try:
      number_of_disks = int(input())
      # The largest disk = n - 1; the smallest (top) disk = 0
      hanoi_towers = [[disk for disk in range(number_of_disks - 1, -1, -1)], [], []]
      solve_towers_of_hanoi(number_of_disks, hanoi_towers, 0, 2, 1)
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
