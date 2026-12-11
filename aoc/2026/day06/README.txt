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

Via backtracking search, we can use the edges to come up with a grid.
However, the grid may be off by a few rotations, a reflection, and a translation.

For example, suppose we get a grid that was rotated 90 degrees counter-clockwise
when trying to generate the grid:

2--5--7
|  |  |
9--6--8
|  |  |
4--1--3

Sample coordinates:
1: (11, 20)
2: (10, 22)
3: (12, 20)

WLOG, let grid[x][y] be the node at position x, y in our transformed grid space.
Let V be the coordinate space that the sample points belong to
and W be the coordinate space for our transformed grid.

Let T: V -> W
T(x) = Qx + b, Q is orthogonal

Let r be the point in W with our target ID.

Then, we need to invert T to get r in terms of V coordinate space:

answer = Q^T(r - b)


Part 2 - Finding Q
------------------

Using the sample points, in V space, the displacements are

d12 = p2 - p1 = (-1,  2)
d13 = p3 - p1 = ( 1,  0)

Based on the grid we have above, in W space, the displacements are

d12' = (0, 0) - (2, 1) = (-2, -1) = Q(-1,  2)
d13' = (2, 2) - (2, 1) = ( 0,  1) = Q( 1,  0)

Q = [[a, b],
     [c, d]]

-a + 2b = -2
 a + 0b =  0

-c + 2b = -1
 c + 0d =  1

Let A = [[-1, 2]
          [1, 0]]

a, b is A^{-1}d12'
c, d is A^{-1}d13'


Part 2 - Wrap up
------------------

b = p1' - Q @ p1.

Since Q is orthogonal, the inverse is Q^T, so
the inverse of this affine path is T(p) = Q^T(p - b).

So, plug in the target node coordinates to find the answer.
