# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```text
----- Task 1: find_file -----
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
None
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
None
----- Task 2: count_files -----
9
----- Task 3: total_size -----
374
----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
    workout.m3u
  empty_folder
```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   - *The book uses a box containing boxes. Say what the base case corresponds to.*

Recursion is when solving a problem requires breaking it down into smaller problem and a function solves it by calling itself repeatedly 
on those smaller versions of that same problem until it reaches a specific case where it can stop.
A base case corresponds to the specific case that stop the function call. That's the boundary we set for the function so that it stops calling itself back. 

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**

Because an empty folder is still a valid folder; it just has no children. If we incorrectly treat an empty folder as an error, 
the recursive search may stop or throw an exception even though the file system structure is perfectly valid.

3. **A folder nested 10,000 levels deep would crash your code. Why?**

Because resolving that problem with recursion will weight heavily on the stack, which resides on memory. 
each recursive call adds a new frame to the call stack. With a folder nested 10,000 levels deep, 
the program would exceed Python’s recursion limit and raise a RecursionError before reaching the deepest folder. 
This, to prevent an end in not sufficient memory leading to a stack overflow. 