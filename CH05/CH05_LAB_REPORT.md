# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your cache hit/miss output and your collision comparison.*

```text
MISS: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/about
Contents of http://site.test/about
HIT: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/contact
Contents of http://site.test/contact
HIT: http://site.test/home
Contents of http://site.test/home
10
20
None
0.6
6
3
8
4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - *Mailboxes in a lobby, or a coat check, both work. Say what the hash function corresponds to.*
   
   A hash table is like a set of mailboxes. Each mail has a key, and a hash function is a mapping of where in the mailboxe each mail should go into. 
   Later, when you want the information back, the same hash function tells you which mailbox to check, so you do not have to search through everything and waste time.  

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**

	Lookup becomes slower when too many keys are sent to the same slot. This may create many collisions and/or longer chains, so the program has to search through several items instead of going directly to one. 
	A poor hash function or a table with too few slots can cause this problem.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**

	I see it in everyday browsing, streaming apps and even video. This is also common and helpfull in gaming.
