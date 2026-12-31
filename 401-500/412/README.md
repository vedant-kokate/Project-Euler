# 412 · Gnomon Numbering

How I got to the solution of [problem 412](https://projecteuler.net/problem=412). The code is in [412.py](412.py).

Take an m × m grid and cut the n × n block out of its top-right corner, which leaves an L. Fill the cells with 1, 2, 3, ... so that every number is smaller than the one below it and the one to its left. LC(m, n) is the number of ways to do that. The real question is LC(10000, 5000) mod 76543217, an L with 75 million cells.

## Taking cells away

The largest number has to go in the bottom-left corner. Take that cell away, and the next largest can only be the one above it or the one to its right. It felt like a BFS: keep removing cells, where a cell is free once everything below it and to its left is gone.

```
o . .
X o .        X = gone, o = free to take next
X X o
```

What comes next depends only on the shape, not on the order that led to it. So this is a DP. The number of ways to reach a shape is the sum over the shapes one step before it.

```
. . .
X X .
X X X
```

This one can only come from two shapes, which have 3 and 2 ways, so it has 3 + 2 = 5.

A shape is just the number of removed cells in each row, from the bottom up. The one above is (3, 2, 0). The numbers can never go up from one row to the next, so a row can only drop by 1 if it's bigger than the row above it.

That is `ways` in the code, and the full L for (5, 3) is (5, 5, 2, 2, 2). It gave 42 for LC(3, 0) and 250250 for LC(5, 3), both matching the problem. But LC(10, 5) already goes through 124,130 shapes and LC(12, 6) through 1,778,966, so 10000 was never going to happen.

## Hooks

The way out is a known theorem, the hook length formula. The hook of a cell is the cell itself, plus the cells above it, plus the cells to its right. For the five-cell shape:

```
2 1
4 3 1
```

**ways = (number of cells)! / (product of all the hooks)**

Here that's 5! / (4 × 3 × 1 × 2 × 1) = 120 / 24 = 5, the same as before, without looking at any smaller shape. I used the theorem without proving it.

## Three squares

Multiplying 75 million hooks one by one is slow, but they follow a pattern. In a full square, every step up or right lowers the hook by 1, so whole diagonals share the same value:

```
3 2 1
4 3 2        5¹ × 4² × 3³ × 2² × 1¹
5 4 3
```

9! divided by that is 42 again.

The L isn't a full square, and the hooks jump where the tall columns end. So I cut it there:

```
C
A B
```

Inside each block the pattern holds. B and C are mirror images, so they have the same product. When m = 2n, all three are n × n squares, and only the starting hook in the bottom-left cell is different:

- A starts at 2m − 1, which is 19999
- B and C start at m − 1, which is 9999

From there the hook goes down by 1 each time, and the number of cells that share it goes 1, 2, 3, ..., n and back down to 1. So a block of 25 million cells needs only 9999 different hooks.

**LC(m, n) = (m² − n²)! / (A × B × C)**

## Getting it right

Everything is mod 76543217, so dividing means multiplying by the modular inverse. That's safe here, because 76543217 is prime and every hook is much smaller than it.

The maths was done by now, but the code took a few tries:

- I went up to the longest diagonal and forgot to come back down.
- I multiplied by hook × count instead of hook^count. Once the count reached 0, the whole product became 0.
- I divided by the side square only once, and there are two of them. LC(10, 5) came out as 24274507.
- After fixing that it still looked wrong, because I was testing with (5, 3). The side blocks there are 2 × 3, not squares, so `get_square` doesn't work for it.

With (10, 5) it gave **61251715**, which matches the problem.

The full run takes about 6 seconds, nearly all of it on the factorial of 75 million.
