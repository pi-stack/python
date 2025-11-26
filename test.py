from typing import List, TypeVar

#!/usr/bin/env python3
"""
Simple bubble sort implementation.

Usage:
  python test.py
"""


T = TypeVar("T")


def bubble_sort(items: List[T]) -> List[T]:
  """
  Sorts the list in-place using bubble sort and returns it.
  This is a stable, O(n^2) sorting algorithm (best for small lists or teaching).
  """
  n = len(items)
  # Make a copy to avoid surprising caller if they expect a new list.
  arr = items[:]  
  for i in range(n):
    swapped = False
    # Last i elements are already in place
    for j in range(0, n - 1 - i):
      if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
        swapped = True
    if not swapped:
      break
  return arr

# add some comments for testing
if __name__ == "__main__":
  sample = [64, 34, 25, 12, 22, 11, 90]
  print("Unsorted:", sample)
  print("Sorted:  ", bubble_sort(sample))