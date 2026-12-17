def down_heap(li, k, end):
  # a[i] <= a[2i + 1]
  # a[i] <= a[2i + 2]
  new_elem = li[k]
  while 2 * k + 1 < end:
    child = 2 * k + 1  # left
    # max child
    if child + 1 < end and li[child] < li[child + 1]:
      child += 1
    if new_elem >= li[child]:
      break
    li[k] = li[child]
    k = child
  li[k] = new_elem


def heap_sort(li):
  size = len(li)
  # max-heap
  for i in range(size // 2 - 1, -1, -1):
    down_heap(li, i, size)
  # max -> end
  for i in range(size - 1, 0, -1):
    li[0], li[i] = li[i], li[0]
    down_heap(li, 0, i)
  return li
