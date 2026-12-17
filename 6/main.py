import random


def merge_sort(a):
  def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
      if left[i] <= right[j]:
        result.append(left[i])
        i += 1
      else:
        result.append(right[j])
        j += 1
    while i < len(left):
      result.append(left[i])
      i += 1
    while j < len(right):
      result.append(right[j])
      j += 1
    return result
  if len(a) <= 1:
    return a
  middle = len(a) // 2
  left = merge_sort(a[:middle])
  right = merge_sort(a[middle:])
  return merge(left, right)


def main():
  a = []
  min_value = 0
  max_value = 256
  fname = 'result'
  print(f'Default filename: {fname}')
  print('Algorithm Merge Sort')
  print('1. Generate a list of x elements with pseudorandom values in range min_value..max_value')
  print('2. Set min_value')
  print('3. Set max_value')
  print('4. Print list')
  print('5. Print the element at position p')
  print('6. Sort using the merge sort algorithm')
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
        a = merge_sort(a)
        with open(fname + '.merge', 'w') as temp_file:
          temp_file.write(''.join(str(i) + ', ' for i in a).strip(', '))
      elif n == 7:
        fname = input('fname ')
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
