def solve_towers_of_hanoi(number_of_disks, hanoi_towers, source_tower, ціль, допоміжна_вежа):
  if number_of_disks:
    # перенести n-1 дисків з початкового на допоміжний
    задача_ханойських_веж(number_of_disks - 1, hanoi_towers, source_tower, допоміжна_вежа, ціль)
    # найбільший диск: початкова вежа -> цільова
    диск = hanoi_towers[source_tower].pop()
    hanoi_towers[ціль].append(диск)
    print(f"Перемістити диск {диск} із кілочка {source_tower} на кілочок {ціль}")
    # перенести n-1 дисків з допоміжного на цільовий
    задача_ханойських_веж(number_of_disks - 1, hanoi_towers, допоміжна_вежа, ціль, source_tower)


def main():
  print('Recursive algorithm Towers of Hanoi')
  print('Press Ctrl+C to exit')
  print('Enter the number of disks (integer > 0)')
  while True:
    try:
      диски = int(input())
      # найбільший диск = n - 1, найменший (зверху) = 0
      ханойські_вежі = [[диск for диск in range(диски - 1, -1, -1)], [], []]
      solve_towers_of_hanoi(диски, ханойські_вежі, 0, 2, 1)
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == 'main':
  main()
