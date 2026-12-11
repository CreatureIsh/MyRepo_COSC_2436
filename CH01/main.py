import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


# --- Exercise 1: linear search ---
def linear_search(arr, item):
    """
    Search for `item` in `arr` one element at a time.
    Returns a tuple: (index_found_or_None, number_of_steps_taken)
    """
    
    steps = 0                                   # Initialize a steps counter to 0 
    for index, value in enumerate(arr):         # Loop through each element of arr, keeping track of its index
        steps += 1                              # Increments the steps counter each time it checks an element    
        if value == item: 
            return index, steps                 # if the current element equals item, return (index, steps)    
    return None, steps                          # Returns (None, steps) if the loop finishes without finding item


# --- Exercise 2: binary search ---
def binary_search(arr, item):
    """
    Search for `item` in a SORTED `arr` by repeatedly checking the middle
    element and eliminating half the remaining items.
    Returns a tuple: (index_found_or_None, number_of_steps_taken)
    """
    # The halves we are suppose to have when guessing
    low = 0
    high = len(arr) - 1                
    steps = 0                                   # Initializing the counter to 0
    while low <= high:                          # Conditional looping as long as low <= high:
        steps +=1                               # Tracking the steps count needed to perform the operation
        mid = (low + high) // 2                 # "mid" is the index of half of the list  (rounding down to early integer)
        guess = arr[mid]                        # Setting guess to the value at mid
        if guess == item:
            return mid, steps                   # Return (mid, steps) if the guessed value is item.
        elif guess > item:
            high = mid - 1                      # Otherwise discard higher half if guess > item
        else:
            low = mid + 1                       # Or discard lower half if guess < item
    return None, steps                          # If the loop ends without finding item, return (None, steps)


# --- Exercise 3: confirm step counts from the book's exercises ---
def max_steps_binary_search(n):
    """
    Build a sorted list of size n (values 0..n-1) and search for an item
    that is NOT present (worst case). Return only the number of steps taken.
    """
    arr = list(range(n))                        # A sorted list of n elements
    index, steps = binary_search(arr, -1)       # call binary_search on that list for an item not present
    return steps                                # Returns just the steps count


if __name__ == "__main__":
    # Hardcoded sample sorted list for basic testing (Exercises 1 & 2)
    sample_sorted_list = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 72, 89, 95]

    # Calling linear_search on sample_sorted_list for item 67, storing results in two custom given values and printin them
    found_index_linear, steps_linear = linear_search(sample_sorted_list, 67)
    print("****Linear search results:****")
    print("index:", found_index_linear)
    print("steps:", steps_linear)

    # Calling binary_search on sample_sorted_list for item 67, storing results in two custom given values and printin them
    found_index_binary, steps_binary = binary_search(sample_sorted_list, 67)
    print("****Binary search results:****")
    print("index:", found_index_binary)
    print("steps:", steps_binary)

    # --- Exercise 3: confirm step counts from the book's exercises ---
    book_sizes = (128, 256, 1024, 2048)
    print ("****Book's exercises****")
    for n in book_sizes:
        # Call max_steps_binary_search function with book_sizes elements and store the results in `steps`, then compare the binary_search actual steps for a given number with its mathematical estimate.
        steps = max_steps_binary_search(n)
        naive_formula = math.ceil(math.log2(n)) + 1 
        print("For the size:", n)
        print("step:", steps)
        print("estimation", naive_formula)

    # --- Exercise 4: empirical growth, linear vs. binary ---
    sizes = [10, 100, 1000, 10000, 100000, 1000000]
    linear_counts = []
    binary_counts = []

    for n in sizes:
        arr = list(range(n))                    # TODO: build a sorted list of size n using list(range(n))
        found_index_linear, steps_linear = linear_search(arr, -1)    # Search for an item not in the list using linear_search
        found_index_binary, steps_binary = binary_search(arr, -1)    # Search for an item not in the list using binary_search
        # Append each step count to linear_counts and binary_counts and print n, the linear step count, and the binary step count
        linear_counts.append(steps_linear)
        binary_counts.append(steps_binary)
        print("For n =", n,",", "Linear steps =", steps_linear, "and Binary steps =", steps_binary)

    # Plot comparisons vs n for both algorithms
    plt.figure(figsize=(8, 5))
    # TODO: plot sizes vs linear_counts with marker="o" and label "Linear search: O(n)"
    plt.plot(sizes, linear_counts, marker="o", label= "linear_search: O(n)")
    # TODO: plot sizes vs binary_counts with marker="o" and label "Binary search: O(log n)"
    plt.plot(sizes, binary_counts, marker="o", label= "binary_search: O(log n)")
    plt.xscale("log")
    plt.xlabel("List size (n)")
    plt.ylabel("Comparisons (worst case)")
    plt.title("Growth of linear vs. binary search")
    plt.legend()
    plt.tight_layout()
    plt.savefig("Linear_Vs_Binary_search.png")
    plt.close()
    

    # --- Exercise 5 (Bonus): verify step counts for 1024 vs 2048 names ---
    # TODO: call max_steps_binary_search(1024) and store the result
    steps_1024 = max_steps_binary_search(1024)
    # TODO: call max_steps_binary_search(2048) and store the result
    steps_2048 = max_steps_binary_search(2048)
    print("The step counts for 1024 is", steps_1024)
    print("While 2048's step count is", steps_2048)