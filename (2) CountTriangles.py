# Problem 2/ CountTriangles

def solution(A):

    # Set the variables
    N = len(A)
    count = 0

    # Check if N is 3 or greater
    if N < 3:
        return 0
    
    # Sort the Array
    A.sort()

    for i in range(N - 1, 1, -1):
        left = 0
        right = i -1

        # Check if the left has met with the right
        while left < right:

            # Check if the triangle is valid
            if A[left] + A[right] > A[i]:

                # Increase the count
                count += right - left
                right -= 1
            
            else:
                left += 1
            
    # Return the count
    return count