# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your BFS and DFS orders, your encode/decode round trip, and your bit counts.*

```text
@ BFS order:
root
docs
media 
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css

@ DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css

@ Encode/ Decode rount trip:
Original text:
huffman coding builds trees from frequencies

Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100

Decoded text:
huffman coding builds trees from frequencies

Round trip matches original:
True

@ Bit counts:
Fixed-width bit count (8 times length of string):
352

Compressed bit count:
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - *Searching a building floor by floor, versus following one hallway to its end.*

	BFS is like searching a building floor by floor, checking every room on one floor before moving to the next. DFS is like following a hallway to its end before going back and exploring another hallway.

2. **Why do frequent letters get shorter codes? Use your own code table.**

	Huffman coding assigns shorter binary codes to frequently occurring characters to reduce the total number of bits needed to represent a message. In my code table, the letter e appears five times and receives the three-bit code 011, 
	while the letter h appears only once and receives the six-bit code 111100. This approach reduces the total bit count from 352 to 179 bits.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**

	Huffman coding uses prefix-free codes, meaning that no character's code is the prefix of another character's code. The decoder follows the binary tree until it reaches a leaf, identifies the corresponding character, 
	and then returns to the root to decode the next character.
