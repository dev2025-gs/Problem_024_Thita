

def guessNumber(self, n):
    """
    :type n: int
    :rtype: int
    """
    # Initialize the search range
    low = 0
    high = n

    # Binary search loop
    while low <= high:
        # Calculate the middle value
        mid = low + (high - low) // 2

        # Call the guess API
        result = guess(mid)
        if result == 0:
            # Found the correct number
            return mid
        elif result == 1:
            # The picked number is higher than mid
            low = mid + 1
        else:
            # The picked number is lower than mid
            high = mid - 1
            