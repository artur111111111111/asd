import random


def Q(a, x):
  a += [x]
  i = 0
  while a[i] != x:
    i += 1
  a.pop()
  return -1 if i == len(a) else i


def B(a, x):
  left = 0
  right = len(a) - 1
  while left <= right:
    middle = (left + right) // 2
    if a[middle] == x:
      if middle == 0 or middle != 0 and a[middle - 1] != x:
        return middle
      right = middle - 1
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return -1


def main():
  a = []
  min_value = 0
  max_value = 256
  print("Binary search")
  print('Algorithm Q - fast linear search')
  print('Algorithm B - binary search')
  print('In this implementation, both algorithms return -1 if the element is not found in the array')
  print('1. Generate a list of x elements with pseudorandom values between min_value and max_value')
  print('2. Set min_value')
  print('3. Set max_value')
  print('4. Display the list')
  print('5. Display the element at position p')
  print('6. Search for the value x using Algorithm Q')
  print('7. Search for the value x using Algorithm B')
  while True:
    try:
      n = int(input('> '))
      if n == 1:
        a = [random.randint(min_value, max_value) for i in range(int(input('x ')))]
        a.sort()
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
        print(B(a, int(input('x '))))
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
