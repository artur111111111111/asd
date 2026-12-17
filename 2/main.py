def solve_towers_of_hanoi(number_of_disks, ханойські_вежі, початкова_вежа, ціль, допоміжна_вежа):
  if number_of_disks > 0:
    # перенести n-1 дисків з початкового на допоміжний
    задача_ханойських_веж(number_of_disks - 1, ханойські_вежі, початкова_вежа, допоміжна_вежа, ціль)
    # найбільший диск: початкова вежа -> цільова
    диск = ханойські_вежі[початкова_вежа].pop()
    ханойські_вежі[ціль].append(диск)
    print(f"Перемістити диск {диск} із кілочка {початкова_вежа} на кілочок {ціль}")
    # перенести n-1 дисків з допоміжного на цільовий
    задача_ханойських_веж(number_of_disks - 1, ханойські_вежі, допоміжна_вежа, ціль, початкова_вежа)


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
