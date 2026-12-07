# 313 · Sliding Game

My working on paper for [problem 313](https://projecteuler.net/problem=313). The solution is [313.py](313.py).

## Counting the moves

![Handwritten working: the number of moves for an m × n grid and for an n × n grid](moves.jpg)

For an m × n grid with m > n:

- Moving the empty square up to the red counter takes (m − 1) + (n − 1) moves.
- Each diagonal step of the red counter takes 3 moves for each of its 2 turns, so the diagonal part takes 6(n − 1) moves.
- Each horizontal step takes 5 moves, so the horizontal part takes 5(m − n − 1) moves.

So S(m, n) = m + n − 2 + 6(n − 1) + 5(m − n − 1) = **6m + 2n − 13**.

For a square n × n grid, the path is all diagonal, 6(n − 1) moves. The empty square reaches the counter 3 moves early, after (n − 1) + (n − 1) − 3 moves.

So S(n, n) = 6(n − 1) + 2n − 5 = **8n − 11**.

## When the number of moves is p²

![Handwritten working: which grids need exactly p² moves](equation.jpg)

**Square grids never work.** 8n − 11 = p² means p² + 11 has to be divisible by 8, so p² mod 8 would have to be 5. A square mod 8 is always 0, 1 or 4, so this never happens.

**For m > n ≥ 2**, 6m + 2n − 13 = p² gives n = (p² + 13 − 6m) / 2.

- n ≥ 2 gives m ≤ (p² + 9) / 6.
- n < m gives 8m > p² + 13, so m > (p² + 13) / 8.

So for each prime p, the number of grids is the count of whole numbers m in that range. It is doubled, because an n × m grid takes the same number of moves as an m × n one:

```python
2 * ((p*p + 9) // 6 - (p*p + 13) // 8)
```

The solution adds this up over every prime below 10⁶.
