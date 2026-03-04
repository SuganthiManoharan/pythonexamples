def find_first_index(data_array, target_integer):
    """
    Searches an array of integers for a given integer and returns the index
    of the first occurrence.

    Args:
        data_array (list): A list of integers to search through.
        target_integer (int): The integer value to search for.

    Returns:
        int or str: The index of the first occurrence of the target_integer,
                    or "None" if the integer is not found.
    """
    # We iterate through the array using the index, starting at 0
    for i in range(len(data_array)):
        
        # Check if the element at the current index matches the target integer
        if data_array[i] == target_integer:
            # If a match is found, return the current index immediately.
            # This ensures we return the index of the *first* occurrence.
            return i
            
    # If the loop completes without finding a match (i.e., the return statement 
    # inside the loop was never executed), the integer is not in the array.
    return "None"


def sum_integers_while(data_array):
    """
    Iterates through an array using a while loop, sums all integer elements, 
    and returns the total sum.
    
    Args:
        data_array (list): An array containing elements of any data type.
        
    Returns:
        int: The sum of all integer elements found in the array, or 0 if none are found.
    """
    
    # Initialize the accumulator for the sum
    total_sum = 0
    
    # Initialize the index for the while loop iteration
    index = 0
    
    # Get the length of the array to set the loop condition
    n = len(data_array)
    
    # Use a while loop to iterate through the array elements
    while index < n:
        
        # Get the current element
        element = data_array[index]
        
        # Check if the element's data type is an integer
        # isinstance(element, int) is the robust way to check for type integer
        if isinstance(element, int):
            # If it is an integer, add its value to the total sum
            total_sum += element
            
        # Move to the next element in the array
        index += 1
        
    # Return the final sum. If no integers were added, this will be 0.
    return total_sum