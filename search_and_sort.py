import time

def bubble_sort(arr):
    n = len(arr)
    steps = 0
    print(f"Starting Bubble Sort on: {arr}\n")
    
    arr_copy = list(arr)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            steps += 1
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True
                print(f"  Step {steps}: Swapped {arr_copy[j+1]} and {arr_copy[j]} -> {arr_copy}")
        
        if not swapped:
            break
            
    print(f"\nSorted array: {arr_copy} (Finished in {steps} steps)\n")
    return arr_copy

def binary_search(arr, target):
    print(f"Starting Binary Search for target [{target}] on sorted array: {arr}")
    
    left = 0
    right = len(arr) - 1
    steps = 0
    
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        print(f"  Iteration {steps}: Left index={left}, Right index={right}, checking Midpoint index {mid} (Value: {arr[mid]})")
        
        if arr[mid] == target:
            print(f"\nTarget found at index {mid} in {steps} iterations.\n")
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    print(f"\nTarget {target} not found in the array.\n")
    return -1

if __name__ == "__main__":
    unsorted_data = [64, 34, 25, 12, 22, 11, 90]
    sorted_data = bubble_sort(unsorted_data)
    search_target = 22
    binary_search(sorted_data, search_target)
