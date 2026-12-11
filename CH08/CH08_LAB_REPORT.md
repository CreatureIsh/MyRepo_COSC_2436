# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```text
@ Tree heights and comparison counts:
=== PART 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12

@ AVL result:
=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4

```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - *A "guess higher / guess lower" game works. Say what a node corresponds to.*

	A binary search tree is like a “guess higher or guess lower” game. Each node stores one value. If the value you are looking for is smaller than the current node, you go left. 
	If it is larger, you go right. A node is like one decision point in the search. 

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**

	In my mixed-order tree, values were distributed on both the left and right sides, so the tree stayed relatively balanced. 
	In the sorted-order tree, every new value was larger than the previous one, so each value was inserted to the right. 
	This made the tree look like a linked list, so searching could require checking almost every node instead of eliminating large parts of the tree.

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**

	A balanced tree is useful for a database index because it keeps the tree height small, allowing searches and insertions to remain efficient. 
	Instead of checking records one by one, the tree uses comparisons to quickly choose which branch to follow, giving approximately O(log n) search and insertion performance.
