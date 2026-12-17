import random


def insertion_sort(a):
  for i in range(1, len(a)):
    v = a[i]
    j = i - 1
    while j >= 0 and a[j] > v:
      a[j + 1] = a[j]
      j -= 1
    a[j + 1] = v
  return a


def main():
  a = []
  min_value = 0
  max_value = 256
  fname = 'result'
  print('Press Ctrl+C to exit')
  print(f'Default filename: {fname}')
  print('Insertion Sort algorithm')
  print('1. Generate a list of x elements with pseudorandom values min_value..max_value')
  print('2. Set min_value')
  print('3. Set max_value')
  print('4. Print list')
  print('5. Print the element at position p')
  print('6. Sort using insertion sort')
  print('7. Change the filename (fname) used to save the data')
  while True:
    try:
      n = int(input('> '))
      if n == 1:
        a = [random.randint(min_value, max_value) for i in range(int(input('x ')))]
        with open(fname + '.txt', 'w') as temp_file:
          temp_file.write(''.join(str(i) + ', ' for i in a).strip(', ')) 
      elif n == 2:
        min_value = int(input('min_value '))
      elif n == 3:
        max_value = int(input('max_value '))
      elif n == 4:
        print(''.join(str(i) + ', ' for i in a).strip(', '))
      elif n == 5:
        print(a[int(input('p '))])
      elif n == 6:
        a = insertion_sort(a)
        with open(fname + '.insertion', 'w') as temp_file:
          temp_file.write(''.join(str(i) + ', ' for i in a).strip(', '))
      elif n == 7:
        fname = input('fname ')
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print()



if __name__ == '__main__':
  main()
