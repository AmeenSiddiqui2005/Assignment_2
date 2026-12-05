# Problem 4/ Distinct

def solution(A):

    # Set up the variables
    Distinct = set()

    # Set up the for loop
    for i in A:
        Distinct.add(i)
    
    return len(Distinct)
