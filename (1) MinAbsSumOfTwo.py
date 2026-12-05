# Problem 1/ MinAbsSumOfTwo

def solution(A):

    # Sort the Array
    A.sort()

    # Set the variables
    left = 0
    right = len(A) - 1
    min_abs_sum = abs(A[left] + A[right])

    # Run through the array
    while left <= right:

        # Set the variable of current sum
        current_sum = abs(A[left] + A[right])

        # Check if the current sum is the smallest
        if current_sum < min_abs_sum:
            min_abs_sum = current_sum
        
        # Check if the current sum equals 0
        if min_abs_sum == 0:
            return 0

        # Check if the left array is larger than the right array
        if abs(A[left]) > abs(A[right]):
            left += 1

        # Else
        else:
            right -= 1
    
    # Return the minimum absolute sum
    return min_abs_sum