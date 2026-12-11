# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your benchmark table — all six rows, including any `RecursionError`.*

```text
Part 3: Benchmark

Shape            Strategy     Result
unsorted         first        0.002493
unsorted         random       0.003560
sorted           first        RecursionError
sorted           random       0.002527
reverse sorted   first        RecursionError
reverse sorted   random       0.002717
```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - *Splitting a pile of papers by last name works. Say what the pivot corresponds to.*

	Quicksort is like sorting a pile of papers by last name. You choose one paper with a specific name as a reference (called pivot). Then you split the other papers into two groups: names that are same as the reference and the other different ones. You repeat the same process on each other names' groups until everything is in order

2. **A random pivot usually avoids the worst case. Why does randomness help here?**

	Randomness helps because it makes it less likely that the pivot will repeatedly be one of the smallest or largest values. That usually gives more balanced partitions, so the problem shrinks faster and avoids the very uneven splits that can make quicksort slow.

3. **Where does sorting show up in software you actually use?**

	Sorting appears in many everyday applications, such as ordering emails by date, sorting files by name or size, ranking search results, arranging products by price, sorting songs or playlists, and ordering game leaderboards by score.
