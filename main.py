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


def main():
  print('Програма для пошуку найбільшого спільного дільника')
  print('Використовується алгоритм Евкліда та метод послідовного пошуку')
  print('Ctrl + C для вихіду з програми')
  while True:
    try:
      m = int(input('m (ціле число більше нуля) '))
      n = int(input('n (ціле число більше нуля) '))
      print('НСД (алгоритм Евкліда)', знайти_НСД_алгоритмом_Евкліда(m, n))
      print('НСД (метод послідовного перебору)', знайти_НСД_методом_послідовного_перебору(m, n))
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)

main()
