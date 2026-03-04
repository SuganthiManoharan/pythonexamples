def selection_sort(arr, ascending=True):

    n = len(arr)
    
    # Outer loop iterates through all elements of the array
    for i in range(n):
        
        # Assume the current element is the minimum/maximum
        best_index = i
        
        # Inner loop finds the actual minimum/maximum element in the unsorted portion (from i+1 to the end)
        for j in range(i + 1, n):
            
            if ascending:
                # Find the index of the minimum element for ascending sort
                if arr[j] < arr[best_index]:
                    best_index = j
            else:
                # Find the index of the maximum element for descending sort
                if arr[j] > arr[best_index]:
                    best_index = j
        
        # Swap the found minimum/maximum element with the element at the current position 'i'
        arr[i], arr[best_index] = arr[best_index], arr[i]
        
    return arr

def insertion_sort(arr, ascending=True):
    n = len(arr)
    
    # Traverse through 1 to n
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        
        # Move elements of arr[0..i-1], that are greater/smaller than key,
        # to one position ahead of their current position
        while j >= 0 and ((ascending and arr[j] > key) or (not ascending and arr[j] < key)):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    
    return arr

