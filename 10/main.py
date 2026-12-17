import random
import time


def Q(a):
  if len(a) <= 1:
    return a
  return Q([n for n in a if n < a[0]]) + [n for n in a if n == a[0]] + Q([n for n in a if n > a[0]])


def is_sorted(a):
  return min([a[i - 1] <= a[i] for i in range(1, len(a))])


def main():
  min_value = 1
  max_value = 256
  timer = False
  save = False
  seed = None
  fname = 'result'
  ftype_sequence = '.txt'
  ftype_sorted = '.txt2'
  a = []
  print('Quick Sort')
  print(f'Default values: min_value = {min_value}, max_value = {max_value}')
  print('Press Ctrl+C to exit')
  print()
  help()
  while True:
    try:
      cmd = int(input('> '))
      # timer
      if cmd == 8:
        timer = not timer
      # save
      elif cmd == 9:
        save = not save
      # if timer
      if timer:
        begin = time.perf_counter()
      #
      if cmd == 1:
        a = [random.randint(min_value, max_value) for i in range(int(input('n ')))]
        if save:
          with open(fname + '.' + ftype_sequence, 'w') as tmp:
            tmp.write(''.join(str(i) + ' ' for i in a))
      elif cmd == 2:
        print(a)
      elif cmd == 3:
        seed = input('seed ')
        random.seed(seed)
      elif cmd == 4:
        print(seed)
      elif cmd == 5:
        min_value = int(input('min_value '))
      elif cmd == 6:
        max_value = int(input('max_value '))
      elif cmd == 7:
        print('min_value', min_value)
        print('max_value', max_value)
      elif cmd == 10:
        fname = input('fname ')
      elif cmd == 11:
        ftype_sequence = input('ftype ')
      elif cmd == 12:
        ftype_sorted = input('ftype ')
      elif cmd == 13:
        print('fname', fname)
        print('ftype_sequence', ftype_sequence)
        print('ftype_sorted', ftype_sorted)
      elif cmd == 14:
        a = Q(a)
        if save:
          with open(fname + '.' + ftype_sorted, 'w') as tmp:
            tmp.write(''.join(str(i) + ' ' for i in a))
      elif cmd == 15:
        print(is_sorted(a))
      elif cmd == 16:
        help()
      # if timer
      if timer:
        print(time.perf_counter() - begin)
    except KeyboardInterrupt:
      exit()
    except Exception as e:
      print(e)


if __name__ == '__main__':
  main()
