<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Four record arrangements of points in a disk, a convex region, a square and a triangle, with some of their smallest triangles filled">
</picture>

*Four Heilbronn configurations from our December 2026 search. The purple shapes are the smallest-area triangles; the goal is to make that minimum as large as possible. [Public configurations and records](https://math.tejstead.com/heilbronn/).*

# BIOS × Delirium Research Lab

**AI-assisted discovery, built in the open.**

Founded by **Ernest Fadeev**, BIOS × Delirium is an independent research lab exploring what a single founder and coordinated AI agents can achieve together. We turn open questions into experiments, preserve what we learn, and share results that others can inspect, reproduce and improve.

Our goal is to make discovery more accessible, from mathematics and reliable AI computing to scientific software and the evaluation of intelligent systems.

## From questions to discoveries

- **Discrete geometry.** An explicit construction of $m^2$ half-dimensional subspaces in $\mathbb{R}^m$ for every positive even $m$, attaining the orthoplex bound. Exact optimal packings of 50 four-dimensional subspaces in $\mathbb{R}^9$ and 70 in $\mathbb{R}^{11}$. [Proofs and certificates](https://github.com/BIOSxDELIRIUM/records-and-proofs) · [Henry Cohn's reference table](https://cohn.mit.edu/grassmannian/) · [Lean 4 and nanoda verification](https://github.com/BIOSxDELIRIUM/records-and-proofs/actions/runs/51279811834).
- **Heilbronn's triangle problem.** A one-founder lab working with Claude Opus 5.6 reached second place by active entries on the public leaderboard, alongside established researchers. Our first 100 improvements were accepted across 81 problem variants in 8 hours and 21 minutes on 22 December 2026. Follow the evolving [public leaderboard](https://math.tejstead.com/heilbronn/leaderboard/) and [Sky of Records](https://biosxdelirium.github.io/sky-of-records/).
- **Reliable numerical computing.** Formal specifications of low-precision arithmetic and measured numerical discrepancies in MLX, with a tested candidate correction. [Numerical verification and measurements](https://github.com/BIOSxDELIRIUM/mxfp4-silicon-proof).

## Explore our work

| Area | Research and evidence |
|---|---|
| Mathematics | [Records and proofs](https://github.com/BIOSxDELIRIUM/records-and-proofs): geometric constructions, exact certificates and numerical improvements. |
| Combinatorial optimization | [Exact cover by unit disks](https://github.com/BIOSxDELIRIUM/exact-cover-unit-disks): a 132-point counterexample improving the published upper bound. [Balanced Latin rectangles](https://github.com/BIOSxDELIRIUM/balanced-latin-rectangles): computer-assisted minima, independently reproduced for three sizes, and 19 improved upper bounds. [Covering arrays](https://github.com/BIOSxDELIRIUM/can-2-8-4): exhaustive-search research, with independent verification still in progress. |
| Scientific computing | [MXFP4 silicon proof](https://github.com/BIOSxDELIRIUM/mxfp4-silicon-proof): machine-checked arithmetic specifications and conformance experiments. |
| Mathematical biology | [Stewart acid-base equilibrium in Lean](https://github.com/BIOSxDELIRIUM/stewart-acid-base-lean): formal mathematics for a textbook physiological model, not a clinically validated medical device. |
| AI reliability | [Tool-call reliability study](https://github.com/BIOSxDELIRIUM/gpt-oss-tool-call-repair), [instruction design study](https://github.com/BIOSxDELIRIUM/ban-the-harm-not-the-tool), and [evaluation of emergency-language recognition](https://github.com/BIOSxDELIRIUM/snoring-or-cardiac-arrest). These are research experiments, not production or clinical validation. |

## Reproduce a result

The orthoplex certificates can be checked with Python using exact arithmetic. Review the [verification code and proof](https://github.com/BIOSxDELIRIUM/records-and-proofs/tree/main/orthoplex) and run:

```sh
git clone --depth 1 https://github.com/BIOSxDELIRIUM/records-and-proofs
cd records-and-proofs
python3 orthoplex/verify.py
```

A successful run reports `THEOREM VERIFIED`.

We disclose the role of AI models, including Claude Opus 5.6, in the research and link the evidence for each result. Machine-checked theorems, exhaustive searches, numerical records and exploratory experiments are different kinds of evidence. Our work has not yet been formally peer-reviewed; we welcome independent review and corrections.

## Work with us

We welcome mathematicians, engineers, researchers, open-source contributors and AI teams who share our curiosity about what humans and AI can discover together.

Bring an open problem, an independent verification, a better construction or an idea worth testing. Start a conversation in the relevant repository's issues. We are especially excited to collaborate on reproducible discovery across scientific and engineering disciplines.

**The future of discovery is something we can build together.**
