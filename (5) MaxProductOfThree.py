# Problem 5/ MaxProductOfThree

def solution(A):
    
    # Set up the variables
    N = len(A)
    A.sort()

    largest_product = A[N - 1] * A[N - 2] * A[N - 3]
    largest_with_negative = A[0] * A[1] * A[N - 1]

    return max(largest_product, largest_with_negative)