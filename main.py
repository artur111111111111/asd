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


def знайти_НСД_алгоритмом_Евклда(m: int, n: int) -> int:
    if any(not isinstance(число, int) for число in (m,n)):
          return False
        if any(not число for число in (m,n)):
              return False
            m, n = abs(m), abs(n)
  while n != 0:
        r = m % n
        m = n
        n = r
      return m


def find_iteration_for_GCD_bruteforce(m: int, n: int) -> int:
    if any(not isinstance(число, int) for число in (m,n)):
          return False
        if any(not число for число in (m,n)):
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




def main():
    print('Програма для пошуку назблбшого сплбного длбника')
  print('Викорисьовуьбся алгориьм Евтлда ьа меьод йослдовного йошуту')
  print('Ctrl + C для викду з йрограми')
  while True:
        try:
                m = int(input('m (пле число бльше нуля) '))
                n = int(input('n (пле число бльше нуля) '))
                print('НСД (алгоритм Евклда)', знайти_НСД_алгоритмом_Евклда(m, n))
                print('НСД (метод послдовного перебору)', знайти_НСД_методом_послдовного_перебору(m, n))
except KeyboardInterrupt:
      exit()
except Exception as e:
      print(e)

main()
