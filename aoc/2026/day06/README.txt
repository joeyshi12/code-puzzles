Day 6: Obscured Airfield
========================

7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

The given list of edges creates a square grid.

4--9--2
|  |  |
1--6--5
|  |  |
3--8--7


Part 1
------

For part 1, the center node should have the same
distance from any corner of the grid.

If we select 3 corners (nodes with 2 edges), there would be a unique node
that would have equal distance from all 3 selections
`d1(x) == d2(x) == d3(x)`.

Iterating through the entire grid to find the node with
all equal distances is acceptable since the number of nodes
is no more than 2000.


Part 2
------

Given the coordinates for IDs 1, 2, 3, we want to find the coordinate of 2026.
Let d1, d2, d3 be the distances of 1, 2, 3 from 2026.

|x2026 - x1| + |y2026 - y1| = d1
|x2026 - x2| + |y2026 - y2| = d2
|x2026 - x3| + |y2026 - y3| = d3

TODO
