def candy(ratings):
    """
    Calculates the minimum number of candies needed to distribute to children
    according to the given rules:
    1. Each child must have at least one candy
    2. Children with higher ratings get more candies than their neighbors
    
    Args:
        ratings: List of integers representing the ratings of children
        
    Returns:
        The minimum number of candies needed
    """
    n = len(ratings)
    if n == 0:
        return 0
    
    # Initialize candies array with 1 candy for each child
    candies = [1] * n
    
    # First pass: from left to right
    # If the current child has a higher rating than the previous one,
    # give them more candies than the previous child
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1
    
    # Second pass: from right to left
    # If the current child has a higher rating than the next one,
    # make sure they have more candies than the next child
    for i in range(n-2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)
    
    # Return the total number of candies
    return sum(candies)

# Test cases
def main():
    # Example 1
    ratings1 = [1, 0, 2]
    print(f"Example 1: ratings = {ratings1}, minimum candies = {candy(ratings1)}")
    
    # Example 2
    ratings2 = [1, 4, 5]
    print(f"Example 2: ratings = {ratings2}, minimum candies = {candy(ratings2)}")

if __name__ == "__main__":
    main()