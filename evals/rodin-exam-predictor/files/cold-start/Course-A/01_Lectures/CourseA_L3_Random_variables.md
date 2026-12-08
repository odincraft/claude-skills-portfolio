# Course A, Lecture 3: Discrete random variables

Slides 1-18. Instructor: Instructor A.

## Expected value (slides 2-6)
E[X] = sum of x * p(x). Var(X) = E[X^2] - (E[X])^2.

## Binomial distribution (slides 7-12)
X ~ Bin(n, p): P(X = k) = C(n,k) p^k (1-p)^(n-k), E[X] = np, Var(X) = np(1-p).

Example 3.1 (slide 9): 10 coin flips, P(exactly 3 heads) = C(10,3)/2^10 = 120/1024 = 0.117.

## Poisson approximation (slides 13-16)
For large n and small p, Bin(n, p) is close to Poisson(np).
Example 3.2 (slide 15): n = 500, p = 0.004: P(X = 0) = e^-2 = 0.135.
