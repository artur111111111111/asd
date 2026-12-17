def solve_towers_of_hanoi(number_of_disks, hanoi_towers, source_tower, target_tower, auxiliary_tower):
  if number_of_disks:
    # перенести n-1 дисків з початкового на допоміжний
    задача_ханойських_веж(number_of_disks - 1, hanoi_towers, source_tower, auxiliary_tower, target_tower)
    # найбільший диск: початкова вежа -> цільова
    disk = hanoi_towers[source_tower].pop()
    hanoi_towers[target_tower].append(disk)
    print(f"Перемістити диск {disk} із кілочка {source_tower} на кілочок {target_tower}")
    # перенести n-1 дисків з допоміжного на цільовий
    solve_towers_of_hanoi(number_of_disks - 1, hanoi_towers, auxiliary_tower, target_tower, source_tower)


def main():
  print('Recursive algorithm Towers of Hanoi')
  print('Press Ctrl+C to exit')
  print('Enter the number of disks (integer > 0)')
  while True:
    try:
      number_of_disks = int(input())
      # найбільший диск = n - 1, найменший (зверху) = 0
      hanoi_towers = [[disk for disk in range(number_of_disks - 1, -1, -1)], [], []]
      solve_towers_of_hanoi(number_of_disks, hanoi_towers, 0, 2, 1)
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == 'main':
  main()
