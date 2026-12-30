# Point sets with many halving lines: 33, 36 and 37 points

Take $n$ points in the plane, no three on a line. A line through two of them is a **halving line** if it splits the other $n-2$ points as evenly as possible: $\frac{n-2}2$ on each side for even $n$, $\frac{n-3}2$ and $\frac{n-1}2$ for odd $n$. Let $h(n)$ be the largest possible number of halving lines.

The integer point sets here show that

$$h(33)\ge127,\qquad h(36)\ge91,\qquad h(37)\ge150 .$$

| $n$ | This repo | Best earlier value found | Known upper bound | Points |
|---|---|---|---|---|
| 33 | **127** | 126 [1] | 130 | [`n33_h127.txt`](points/n33_h127.txt) |
| 36 | **91** | 90 [2] | 94 | [`n36_h91.txt`](points/n36_h91.txt) |
| 37 | **150** | 149 [3] | 154 | [`n37_h150.txt`](points/n37_h150.txt) |
| 39 | 162 | 162 [4] | 168 | [`n39_h162.txt`](points/n39_h162.txt) |

The set for $n=39$ is **not a new record**. Wayde Lyle published a set with 162 first [4]. It is included because removing two of its points, `7337 6939` and `12616 5982`, gives the set for $n=37$.

These are lower bounds. Nothing here shows that they are best possible.

## Check it

Python 3.8 or later, no packages:

```bash
python3 verify.py --self-test
python3 verify.py
```

`verify.py` uses only integer arithmetic. It checks that no three points lie on a line and counts the halving lines in two ways that share no code: from the side of every point for every pair, and by rotating a line about each point. Each file has one point per line, `x y`.

## Where the earlier values come from

Checked on 30 December 2026. A result that I missed is possible, and corrections are welcome.

- **[1]** B. M. Ábrego, M. Cetina, S. Fernández-Merchant, J. Leaños, G. Salazar, *On $\le k$-edges, crossings, and halving lines of geometric drawings of $K_n$*, Discrete Comput. Geom. 48 (2012), 192–215, [arXiv:1102.5065](https://arxiv.org/abs/1102.5065). Table 2 gives $126\le h(33)\le130$.
- **[2]** [RyGuy108/conjecture-lab](https://github.com/RyGuy108/conjecture-lab), 22 December 2026: 90 halving lines, from a 38-point set in [rhyschappell/rcn-records](https://github.com/rhyschappell/rcn-records) by removing two points. The best earlier lower bound found for pseudolines is 88, by S. Bereg and M. Haghpanah, *New algorithms and bounds for halving pseudolines*, CALDAM 2020.
- **[3]** Follows from a public 40-point set by removing three points, as noted in the search ledger of [4].
- **[4]** Wayde Lyle, [halving-lines-28-records](https://github.com/waydelyle/halving-lines-28-records), 30 December 2026. It has new sets for 28 values of $n$ from 34 to 100, but not for 36 or 37.

For $n=33$, $36$ and $37$ points were also removed from the public sets that I could collect, with 33 to 42, 45 and 48 points. The search was complete for up to three points removed and heuristic beyond that. It gave nothing above 126, 90 and 149.

The upper bounds for $n=36$, $37$ and $39$ were computed from the recursive bound in Theorem 2 of [1]. All four upper bounds also hold for pseudolines.

## How the sets were found

They are a by-product of work on the rectilinear crossing number of $K_n$. For $n=33$ and $n=36$, a computer search over sequences of permutations found an arrangement of pseudolines with many halving lines. A numerical optimisation then found points with the same orientations. The set for $n=39$ comes from the same project. For all sets the coordinates were then made smaller, and the counts checked again.

The search programs are not included. The point sets can be checked without them.

The sets were found and checked by Claude, directed by me. No human has refereed this.

## Licence

[MIT](LICENSE).
