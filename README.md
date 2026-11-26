# A five-state proof for OEIS A183304

Let a(n) count binary colourings of the n-by-3 rectangular grid up to simultaneous colour reversal, subject to the following rule. At each cell, at most half of its orthogonal neighbours have its colour. Boundary cells use their actual neighbours. Then

$$
A(x)=\sum_{n\ge1}a(n)x^n=\frac{x(1+x)^2}{1-2x-x^3}.
$$

In particular, $a(1)=1$, $a(2)=4$, $a(3)=9$, and $a(n)=2a(n-1)+a(n-3)$ for every $n\ge4$.

R. H. Hardin introduced the sequence in 2011. Its OEIS entry lists the recurrence as empirical, credits Colin Barker (2012) for the empirical generating function, and records an empirical identity of R. J. Mathar (2026). The contribution here is a proof of these formulas for all lengths. [OEIS A183304](https://oeis.org/A183304)

The [wider-strip results](wider/README.md) give exact recurrences and their minimal orders for widths 4 through 8.

## Counting by the last two rows

Each row is a three-bit word. For rows p, r, s, let V(p,r,s) mean that every bit of r passes the neighbour rule, counting the bit immediately above and below it and the horizontally adjacent bits in r. A missing row at the top or bottom contributes no neighbour.

Start with any pair (p,r) satisfying V(missing,p,r). Append s precisely when V(p,r,s) holds, moving to (r,s). Stop when V(p,r,missing) holds. For n ≥ 2, every admissible board gives exactly one such walk of n−2 steps, and conversely. Complementation has no fixed board, so halving the walk count gives a(n). For n=1 only 010 and 101 qualify.

The table gives all pairs that can occur on an accepted walk. Each six-bit word encodes p followed by r. The start column counts initial pairs in the class. The stop column is 1 if any member may stop (in that case all may). The last column gives the numbers of allowed one-step moves **from each individual member** to classes A through E, in that order.

| Class | Pairs | Start | Stop | Outgoing counts |
|---|---|---:|---:|---|
| A | 001101, 011010, 100101, 110010 | 0 | 1 | 0,0,0,1,1 |
| B | 001110, 011100, 100011, 110001 | 4 | 1 | 1,1,0,0,1 |
| C | 010010, 101101 | 2 | 1 | 0,0,0,1,0 |
| D | 010101, 101010 | 2 | 1 | 0,0,1,1,2 |
| E | 001100, 010011, 010110, 011110, 100001, 101001, 101100, 110011 | 4 | 0 | 0,1,0,0,0 |

For example, from 010|010 the end bits of the middle row already agree with their upper neighbours. At either end there will be three neighbours, so both bits below them must be 1. Of the candidate rows 101 and 111, the latter cannot be continued or terminated: its middle bit already agrees with both horizontal neighbours and with the bit above. Thus the only live move is to 010|101 in D.

To reproduce the whole table, enumerate the 64 ordered pairs and the eight potential next rows. Keep the pairs reachable from an initial pair and from which a stopping pair is reachable. Both reachability tests use the local predicate V. The accompanying script computes the table directly, without using the claimed recurrence.

## Generating functions

Let F be the column vector of generating functions for the number of ways to finish, starting at one specified pair in each class. A stop has weight 1 and each appended row has weight x. If T is the matrix of outgoing counts and e is the stop column, the first-step equations are $F=e+xTF$. The constant term of $I-xT$ is the identity, so the formal power-series solution is unique. The following vector solves the equations by direct substitution:

$$
F=\frac{(1-x+x^2,\ 1,\ 1-x,\ 1+x^2,\ x)^{\mathsf T}}{1-2x-x^3}.
$$

Writing $u=(0,4,2,2,4)$ for the initial multiplicities, we obtain $A(x)=x+(x^2/2)uF$, as claimed. Multiplication by the denominator gives the recurrence, including its first application at n=4. Finally the generating function of A214260, with zero constant term, is $B(x)=x(1+x)/(1-2x-x^3)$. Thus $A(x)=(1+x)B(x)$, proving Mathar's identity $a(n)=b(n)+b(n-1)$ for $n\ge1$. [OEIS A214260](https://oeis.org/A214260)

## Exact verification

Run `python3 verify.py` with standard Python 3. As a second certificate the script retains all 64 states. For n ≥ 2 the unnormalised count is of the form U M^(n−2) W for the full transition matrix M. For n ≥ 5 the recurrence residual therefore equals U M^(n−5) (M³−2M²−I) W. By Cayley–Hamilton these residuals obey a monic recurrence of order 64. The script verifies the first 64 residuals are zero and checks n=4 separately. This finite calculation suffices for all n.

Prepared with AI assistance (OpenAI Codex). This note supplies an independent derivation and makes no claim of priority over proofs under other terminology.
