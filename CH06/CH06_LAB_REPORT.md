# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output for all three searches — reachable, distance, and full path.*

```text
True
True
2
['you', 'claire', 'thom', 'diego']
True
['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']
```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - *Asking your friends, then their friends, is exactly it. Say what the queue corresponds to.*

   Breadth-first search is like asking your friends first, then asking their friends, then the next group after that. 
   It checks the closest connections before moving farther away. The queue is like a waiting line that keeps track of who should be checked next

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**

	Without the searched set, the program can keep adding the same people back into the queue. For example, if A knows B and B knows A, the search could go A → B → A → B repeatedly. 
	The searched set prevents this by remembering who has already been checked.

3. **Where does this show up in real software?**
   - *"People you may know," shortest routes, network hops — pick one and say how it maps.*

   BFS can be used to find the shortest route in a map application. Locations can be represented as nodes and roads as connections. 
   BFS checks nearby routes first, so in an unweighted network it can find the route with the fewest connections or hops.
