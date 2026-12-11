# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your sorted lists and your ranked artist output.*

```text
3
0
0
[2,3,5,6,10]
[]
[1,4,4]
[9,1,5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - *Sorting a hand of cards, or picking players for a team, both work.*

   Selection sort works by repeatedly finding the smallest item in a group and placing it next in the correct order. 
   It is similar to sorting playing cards: you look through the remaining cards, choose the smallest one, place it first, and repeat until all cards are ordered.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - *Answer from what your code does — how many passes, and how much each pass looks at.*		

	It does more than twice the work. Selection sort makes about n passes, and each pass checks many of the remaining elements.  
 Because its running time is O(n^2), doubling the size of the list results in roughly four times as much work.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**	

	Based on this lab, arrays/lists are convenient because we can directly access elements by their index. 
This makes it easy to compare, swap, and process elements. 
Arrays also have a simpler structure and usually use memory efficiently. 
Linked lists require each element to store a reference to the next element and do not provide direct access by index, which can make some operations slower or more complicated.

