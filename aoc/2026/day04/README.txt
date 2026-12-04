Day 4: Perilous Pier
====================

Input: o??v???y

Unique chars = 3 => Min program at least length 3.

Start with l = 3 (candidate length).
The pattern above gives us the following:

o = 0(mod 3)
v = 0(mod 3)

o and v can't both have indices at 0(mod 3), so length 3 won't work.

Try with l = 4

o = 0(mod 4)
v = 3(mod 4)
y = 3(mod 4)

This doesn't work either.

Try l = 5.

o = 0(mod 5)
v = 3(mod 5)
y = 2(mod 5)

Completely fine!!


Algorithm idea
--------------

Find the smallest l, such that no 2 characters have the same indices modulo l.
