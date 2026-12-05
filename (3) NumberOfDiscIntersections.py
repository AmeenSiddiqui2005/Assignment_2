# Problem 3/ NumberOfDiscIntersections

def solution(A):
    
    # Set the variables
    N = len(A)
    Events = []

    # Check if N is greater than 2
    if N < 2:
        return 0

    for i in range(N):
        Events.append((i - A[i], 0)) # Adds to the front
        Events.append((i + A[i], 1)) # Adds to the back

    # Sort events in ascending order
    Events.sort()

    # Set up more variables
    discs = 0
    intersections = 0

    for _, event_type in Events:

        if event_type == 0:
            intersections += discs

            if intersections > 10000000:
                return -1

            discs += 1

        else:
            discs -= 1
    
    return intersections