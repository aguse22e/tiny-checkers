# Tiny Checkers Engine

A checkers engine (8x8 English draughts) in 4,095 bytes of Python 3.13, standard library only. It plays the house ladder through the env at MAKEFUN_ENV_URL.

Engine: bitboard move generation, alpha-beta with iterative deepening to a fixed node budget (15,000 nodes/move), transposition table, killer + history move ordering, quiescence through captures, evaluation with material (man 100, king 130), piece-square terms, a trade term, and mobility. Deterministic: fixed node budget, no clock, no unseeded randomness.

Practice Elo (7 trials): mean 1250 (trial-0 1243, trial-1 1266, trial-2 1244, trial-3 1237, trial-4 1205, trial-5 1303, trial-6 1272). Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC.
