# Lessons (corrections from the user)

## 2026-11-28 · Lessons assumed basics and skipped steps
**What went wrong:** Chapter 1 used white noise, E/Var/Cov rules before teaching them; derivations jumped ("variance of a sum is the sum of variances"); tables gave results without the arithmetic; Quick Check answers were one-line shortcuts. The user lost an hour on lesson 1.2.
**Rules:**
- Teach every prerequisite before first use (Chapter 0 covers E, Var, Cov, correlation, white noise). Start each lesson with a "You need" line.
- Every derivation is numbered steps; each step names the rule it uses. No algebra skipped, even "obvious" expansions.
- Show the arithmetic of every number in a worked table (squares, products, sums), not just results.
- Quick Check answers are exam-style full solutions (Given → Write → Expand → Substitute → Simplify → boxed answer). Shortcuts only as a note after the long method.
- Every process gets a sample-path diagram (tools/visuals/procplot.py).
- Benchmark: the user's midsem primer (`TSA/2. TSA_PRIMER_NOOB_GUIDE_v2 1.md`) — match its step granularity.
