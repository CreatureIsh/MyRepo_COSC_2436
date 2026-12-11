# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your scheduling result, both knapsack answers side by side, your set cover, and your subset counts.*

```text
Part 2: Greedy knapsack choice         Greedy knapsack value

[('stereo', 3000, 4)]                     3000


Part 2: Brute-force knapsack choice             Brute-force knapsack value

[('laptop', 2000, 3), ('guitar', 1500, 1)]               3500


Part 2: Gap between brute force and greedy

500

Part 3: Stations chosen, in order

['kone', 'ktwo', 'kthree', 'kfive']

Part 3: Exact solver combinations to check for 5 stations
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - *Packing a suitcase, or filling a schedule, both work.*

    A greedy strategy means making the best choice available at the moment, then repeating that process without going back to change earlier choices. It is like packing a suitcase by always choosing the most useful item that fits next free space.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**

    In scheduling, choosing the class that ends earliest leaves the most room for later classes, so the greedy choice leads to the optimal result. In the knapsack problem, choosing the most valuable item first can block a better combination of smaller items, so the greedy choice is not always optimal.


3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**

    The Huffman tree algorithm is greedy because it repeatedly combines the two lowest-frequency nodes. In this case, the greedy strategy is exactly optimal, not just an approximation.
