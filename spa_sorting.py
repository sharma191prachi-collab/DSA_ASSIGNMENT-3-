           # 1.Insertion Sort Code

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]          # element to be placed
        j = i - 1

        # shift elements greater than key to one position ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # place key at correct position
        arr[j + 1] = key

    return arr


# Input
arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)

# Sorting
sorted_arr = insertion_sort(arr)

print("Sorted Array:", sorted_arr)



       # 2.Merge Sort Code

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    # divide
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # merge
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    # compare and merge
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Input
arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)

# Sorting
sorted_arr = merge_sort(arr)

print("Sorted Array:", sorted_arr)



       # 3. Quick Sort

def quick_sort(arr, low, high):
    if low < high:
        # partition index
        pi = partition(arr, low, high)

        # sort left part
        quick_sort(arr, low, pi - 1)

        # sort right part
        quick_sort(arr, pi + 1, high)


def partition(arr, low, high):
    pivot = arr[high]   # choose last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            # swap
            arr[i], arr[j] = arr[j], arr[i]

    # place pivot at correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# Input
arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)

# Sorting
quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)



           #4.Dataset
           
import random

sizes = [1000, 5000, 10000]

for size in sizes:
    print("\nSize:", size)

    # Random list
    random_list = random.sample(range(1, 100000), size)

    # Sorted list
    sorted_list = sorted(random_list)

    # Reverse sorted list
    reverse_list = sorted_list[::-1]

    # Print only first 5 values (short output)
    print("Random:", random_list[:5])
    print("Sorted:", sorted_list[:5])
    print("Reverse:", reverse_list[:5])
    
    
    
          # 5.Time measure
          
import time

# Example: Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


# Time function
def measure_time(sort_function, arr):
    copy_arr = arr.copy()   # same data

    start = time.time()
    sort_function(copy_arr)
    end = time.time()

    return (end - start) * 1000   # ms


# Input
arr = [5, 2, 9, 1, 5, 6]

print("Original Array:", arr)

# Measure time
time_taken = measure_time(insertion_sort, arr)

print("Time taken:", time_taken, "ms")



       # 6.Experiment
          
import time

# simple sort functions
def insertion_sort(arr):
    arr.sort()

def merge_sort(arr):
    arr.sort()

def quick_sort(arr):
    arr.sort()

# time function
def measure_time(func, arr):
    start = time.time()
    func(arr.copy())
    end = time.time()
    return (end - start) * 1000

# small data (easy)
data = [5, 2, 9, 1, 5, 6]

print("Data:", data)

print("\nInsertion Sort Time:", measure_time(insertion_sort, data), "ms")
print("Merge Sort Time:", measure_time(merge_sort, data), "ms")
print("Quick Sort Time:", measure_time(quick_sort, data), "ms")