# Exact recurrences for binary strips under the local majority constraint

Fix a width $w$. Let $a_w(n)$ count $n$-by-$w$ binary arrays in which at most half of each cell's orthogonal neighbours have its colour, counting complementary arrays once. Write $A_w(x)=\sum_{n\ge1}a_w(n)x^n$ and take $a_w(0)=0$ for coefficient extraction.

**Theorem.** The following files give $A_w=P_w/Q_w$ in lowest terms over the rationals, with $Q_w(0)=1$. The denominator degree is the least possible order of a homogeneous constant-coefficient recurrence over the rationals that holds for all sufficiently large $n$.

| Width | Sequence | Transfer dimension | Minimal order | Recurrence starts at | Exact coefficients |
|---:|---|---:|---:|---:|---|
| 4 | [A183305](https://oeis.org/A183305) | 16 | 14 | 16 | [P and Q](width-4.json) |
| 5 | [A183306](https://oeis.org/A183306) | 39 | 29 | 32 | [P and Q](width-5.json) |
| 6 | [A183307](https://oeis.org/A183307) | 116 | 93 | 95 | [P and Q](width-6.json) |
| 7 | [A183308](https://oeis.org/A183308) | 314 | 248 | 250 | [P and Q](width-7.json) |
| 8 | [A183309](https://oeis.org/A183309) | 908 | 700 | 702 | [P and Q](width-8.json) |

Both arrays in each JSON file list coefficients in ascending powers, including zero coefficients. If $Q=1+q_1x+\cdots+q_rx^r$, then
$$a_w(n)=-\sum_{i=1}^r q_i a_w(n-i)\qquad(n>\deg P).$$
To recover the initial values as well, set $a_w(j)=0$ for $j<0$ and add $[x^n]P$ to the right-hand side for each $n\ge0$. Since the leading coefficient of $P$ is nonzero, the displayed homogeneous relation fails exactly one index before the listed starting index.

## What this proves in relation to earlier work

R. H. Hardin tabulated these sequences as columns of [A183312](https://oeis.org/A183312). As of 26 November 2026 the entries for widths 4 and 5 list their recurrences as empirical. The fractions here prove both recurrences and the empirical width-4 generating function recorded by R. J. Mathar. For width 6, Robert Israel already proved the order-93 relation in 2019 using a transfer matrix of pairs of rows. Its coefficients provide a separate check of the method below. The width-7 and width-8 entries give terms without a recurrence. We give explicit reduced rational functions for both, without claiming a literature-wide priority search. [Israel's derivation](https://oeis.org/A183307/a183307.pdf)

## A transfer rule for every positive width

Before appending a row, consider one cell of the current row. Its already known neighbours are to its left, right and above when present. Write $e$ for the number with its colour minus the number of the opposite colour. At the bottom boundary the cell passes exactly when $e\le0$. With another row below it, the new excess will be $e+1$ for a matching bit or $e-1$ for a different bit. Hence:

* If $e>1$, neither stopping nor appending can work.
* If $e=0$ or $e=1$, an appended bit must differ.
* If $e<0$, either appended bit works.

The state retains the current row, the set of positions forced to differ on the next row, and whether the board may stop here. Initialise with no row above and fix the first bit of the first row to zero. This picks one board from each complementary pair. Enumerate admissible next rows, compute their states, and keep only states reached in this construction. Every accepted path records one board. Conversely, reading its rows gives the unique path for each admissible board. When several choices reach a common class we count all choices.

The implementation groups states first by whether they may stop. It repeatedly splits each class by the vector of transition multiplicities into current classes. Refinement ends because the state space is finite. In a stable class, each member has the same stop value and the same transition multiplicities to every class. Induction on the number of remaining rows shows that the numbers of completions agree for all lengths. The resulting matrix $T$ has the dimension $d$ given in the table; this construction does not require a claim that the partition itself is minimal.

Let $u$ be the row vector of first-row counts by class and $v$ the column of stop indicators. Then $a_w(n)=uT^{n-1}v$ even for $n=1$, and
$$ A_w(x)=x u(I-xT)^{-1}v. $$
This proves rationality for every fixed width.

## Why a finite certificate proves the formulas for every length

Set $D=\det(I-xT)$ and $N=xu\,\mathrm{adj}(I-xT)v$. Both have degree at most $d$, and $D(0)=1$. For candidate polynomials $P,Q$ it suffices to verify that $QA_w-P$ has zero coefficients from degree zero through $b=d+\max(\deg P,\deg Q)$. Indeed, multiplying by $D$ preserves these zeros and yields the polynomial $QN-PD$ of degree at most $b$. Hence $QN=PD$ identically. This gives the certificate bounds 31, 70, 210, 563 and 1609 for the five widths.

The verifier also checks by the Euclidean algorithm that $P,Q$ are coprime modulo the prime 1,000,000,007 and that both degrees survive reduction. By Gauss's lemma a common nonconstant rational factor would survive this reduction and give a contradiction. Consequently any other eventual recurrence with polynomial $R$, normalised by $R(0)=1$, must have $RA_w$ polynomial and thus $Q\mid R$. This proves minimality.

## Reproduction and discovery

Run `python3 wider/verify.py` from the repository root with standard Python 3 and assertions enabled. It constructs the transfer matrix from the local rule, checks every needed coefficient over the integers, and checks coprimality. The certificates and verification are offline. Separately, we compared the counts at every index from 1 through 200 with Hardin's tables at all five widths, and compared every lag coefficient for widths 4, 5 and 6 with the listed recurrences.

To discover the candidate denominators we generated transfer counts, applied Berlekamp–Massey to their tails modulo successive primes, and reconstructed signed integer coefficients by the Chinese remainder theorem. The verifier uses only the final integer certificates and the combinatorial definition.

Prepared with AI assistance (OpenAI Codex).
