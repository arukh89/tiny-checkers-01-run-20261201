# tiny-checkers-01

A checkers engine for the make.fun tiny-checkers-01 bounty, written in
under 4 KB of Python 3.13 (standard library only).

The engine plays 8x8 English draughts through the competition
environment's HTTP interface. It uses bitboards with precomputed step
and jump tables, negamax search with principal-variation search,
late-move reduction, a transposition table with bound flags, and
capture-only quiescence. The evaluation combines material with
piece-square terms, passed-man runaway bonuses, a trade-when-ahead
term, and a king-activity phase term. Search depth is controlled by
deterministic node budgets that adapt to the opponent level and the
remaining thinking pool, so play is fully reproducible.

The entry point is `main.py` at the repository root.
