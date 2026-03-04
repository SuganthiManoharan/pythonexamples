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

# Example usage:
selection_sorted_array_asc = selection_sort([64, 25, 12, 22, 11], ascending=True)
selection_sorted_array_desc = selection_sort([64, 25, 12, 22, 11], ascending=False)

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