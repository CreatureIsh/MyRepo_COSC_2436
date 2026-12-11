# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your printed step counts and describe what your growth chart shows.*

```text
Linear search results: index 9, steps: 10
Binary search results: index 9, steps: 2

The growth chart show that Binary search grows on a line parallel to x-axis while linear search 
grows towards the top
![Linear Vs. Binary Search](Linear_Vs_Binary_search.png)
```

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - *The book uses looking up a name in a phone book. Say what corresponds to what.*

	Binary search is like looking for a name in a phone book organized alphabetically. 
	You open the phone book in the middle, compare the name on that page with the name you are looking for, 
	and eliminate the half that cannot contain it. You repeat this process until you find 
	the name or determine that it is not present

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - *Answer from what your code does each guess, not from a formula.*

    At each step, binary search eliminates approximately half of the remaining elements by comparing the target 
    with the middle element. When the list doubles in size, the first comparison reduces the search space 
    to approximately its original size, requiring only one additional step in the worst case.

3. **Where does binary search show up in real software?**

	Binary search is used in software that needs to efficiently locate information within sorted data, such as 
	searching sorted indexes, dictionaries, or product identifiers. Instead of examining every element individually, 
	it repeatedly reduces the search space, making searches significantly faster for large datasets.
	
