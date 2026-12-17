import random


def S(a, x):
  i = 0
  while a[i] != x:
    i += 1
    if i > len(a):
      break
  return -1 if i == len(a) else i


def Q(a, x):
  a += [x]
  i = 0
  while a[i] != x:
    i += 1
  a.pop()
  return -1 if i == len(a) else i


def main():
  a = []
  min_value = 0
  max_value = 256
  print('Algorithm Q - fast linear search')
  print('Algorithm S - linear search')
  print('In this implementation both algorithms return -1 if the element is not found in the array')
  print('1. Generate a list of x elements with pseudorandom values in the range min_value..max_value')
  print('2. Set min_value')
  print('3. Set max_value')
  print('4. Display the list')
  print('5. Display the element at position p')
  print('6. Search for the value x using Algorithm Q')
  print('7. Search for the value x using Algorithm S')
  while True:
    try:
      n = int(input('> '))
      if n == 1:
        a = [random.randint(min_value, max_value) for i in range(int(input('x ')))]
      elif n == 2:
        min_value = int(input('min_value '))
      elif n == 3:
        max_value = int(input('max_value '))
      elif n == 4:
        print(''.join(str(i) + ', ' for i in a).strip(', '))
      elif n == 5:
        print(a[int(input('p '))])
      elif n == 6:
        print(Q(a, int(input('x '))))
      elif n == 7:
        print(S(a, int(input('x '))))
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
