Day 3: Foggy Forest
===================

Input:
#...#
.....
.....
.....
#...#

Part 1 task is to find all upright squares in the matrix.
So, for each pair of '#' in each row,
check if they belong in the top edge of a square.

Theoretically this scales badly, but program finishes quickly on the input size:
O(mn^2) time complexity, m := row count, n := column count.


Part 2
------

Now we need to be concerned about rotated squares.
For each pair of points, we need to check if the pair
belongs to the edge of a rotated square.

....#..
.......
#......
.......
......#
.......
..#....

Suppose p1 = (x1, y1), p2 = (x2, y2) are coordinates for the
bottom corners of the rotated square in the above grid.
The displacement vector is
(dx, dy) = (x2 - x1, y2 - y1).

The remaining corners of square can be
found by taking a 90 degree rotation of the displacement vector (-dy, dx)
and adding it to our corners p1, p2.

If we repeat this procedure for all pairs of points, we would
end up counting the same square 4 times, so we need to divide by 4 in the end.

This is a generalized version of part 1 and has a better time complexity:
quadratic time complexity w.r.t. the number of points.
