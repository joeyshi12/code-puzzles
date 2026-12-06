Day 5: Rhythmic Factory
=======================

Part 1 is a straightforwards level order traversal (with max 3 levels)
of all reachable numbers from the given list of operations.

The only time consuming part is to write an op function for each button type.
For any button type with parameters P, I define a base function `b(num, P)`.
Then, the operator of any same button type could be created with
`lambda num: b(num, P)` in Python.

Part 2 can be completed by updating the traversal to a BFS
with a filter for only candidate numbers < 10000.
