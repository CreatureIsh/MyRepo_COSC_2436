# Lab Report — Chapter 11: Dynamic Programming

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your call counts, your printed grid, and both string results.*

```text
Call counts:
3----15
10---2040
18---332408

Printed grid:
Row |  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50
----+---------------------------------------------------------------------------------------------------------------------------------------------------------
  0 |  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0
  1 |  0  0  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3  3
  2 |  0  0  3  4  4  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7  7
  3 |  0  0  3  4  5  7  8  9  9 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12
  4 |  0  0  3  4  5  7  8  9 10 12 13 14 15 15 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18
  5 |  0  0  3  4  5  7  8  9 10 12 13 14 15 15 18 18 19 20 22 23 24 25 25 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28 28
  6 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 19 20 22 23 24 25 26 28 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29 29
  7 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 26 28 29 30 31 32 33 35 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36 36
  8 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 41 43 44 44 44 44 44 44 44 44 44 44 44 44 44 44
  9 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 53 53 53 53 53
 10 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 11 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 12 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 13 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 14 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 15 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 16 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 17 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58
 18 |  0  1  3  4  5  7  8  9 10 12 13 14 15 16 18 19 20 21 22 23 25 26 27 28 29 30 31 33 34 35 36 37 38 39 40 42 43 44 45 46 47 48 49 50 52 53 54 55 56 57 58

The string results:
ish
ish
is
is
```

## Reflection Questions

1. **Explain dynamic programming to someone who has never programmed.**
   - *Writing answers down so you never solve the same problem twice is the core of it.*

   Dynamic programming is a problem-solving technique that breaks a complex problem into smaller problems, stores their answers, and reuses them whenever needed instead of solving the same problems repeatedly.

2. **What has to be true about a problem for the grid to work at all?**
   - *Think about what the grid assumes about the subproblems.*

   The problem must be divisible into smaller subproblems whose solutions can be stored and combined to solve larger subproblems. Each cell must be computable using previously calculated results.

3. **Where does this show up in real software?**
   - *Spell-check suggestions, `git diff`, DNA sequence comparison — pick one and say how it maps.*

   A real tool I've used is document comparison. It is useful for identifying changes between document versions by finding matching sequences while detecting additions and deletions. Dynamic programming helps by storing and reusing previous comparison results, avoiding redundant calculations.
