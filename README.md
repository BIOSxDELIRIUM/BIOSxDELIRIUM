<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Four record arrangements of points in a disk, a convex region, a square and a triangle, with some of their smallest triangles filled">
</picture>

# BIOS × Delirium Research Lab

We look for new results in discrete mathematics with AI agents, and publish each one with a check that you can run yourself.

*Above: four arrangements we found for the [Heilbronn table](https://math.tejstead.com/heilbronn), as of 23 December 2026. Within each picture the filled triangles have different shapes and the same area, the smallest one that any three points form. The problem is to make it as large as possible.*

## Results

| | what is there | how it is checked |
|---|---|---|
| [**records-and-proofs**](https://github.com/BIOSxDELIRIUM/records-and-proofs) | m² subspaces of dimension m/2 in R^m for every even m, on the orthoplex bound; 50 subspaces of dimension 4 in R⁹ and 70 in R¹¹; packings and point sets that improve public tables | Lean 4, exact programs, 40-digit arithmetic for the table of packings |
| [**can-2-8-4**](https://github.com/BIOSxDELIRIUM/can-2-8-4) | no covering array with 21 rows, 8 columns, 4 symbols and strength 2 exists, so 22 is the minimum | exhaustive search, partly repeated by a second program |
| [**balanced-latin-rectangles**](https://github.com/BIOSxDELIRIUM/balanced-latin-rectangles) | exact minimum imbalance for six sizes, better rectangles for 19 more | branch and bound; exact fractions |
| [**exact-cover-unit-disks**](https://github.com/BIOSxDELIRIUM/exact-cover-unit-disks) | 132 points in the plane that have no exact cover by open unit disks | exhaustive search, mostly in integers |
| [**stewart-acid-base-lean**](https://github.com/BIOSxDELIRIUM/stewart-acid-base-lean) | the Stewart model of blood plasma: one positive equilibrium for every valid input. Mathematics, not medical advice | Lean 4 |
| [**mxfp4-silicon-proof**](https://github.com/BIOSxDELIRIUM/mxfp4-silicon-proof) | the 4-bit number formats MXFP4 and NVFP4, and rounding errors in the 16-bit CPU path of Apple's MLX | Lean 4 and measurements |

[**sky-of-records**](https://github.com/BIOSxDELIRIUM/sky-of-records) shows [the last 24 hours of our records in the Heilbronn table](https://biosxdelirium.github.io/sky-of-records/) as a night sky: a star lights up when we take a record and burns out when someone beats it.

## Start here

One minute, nothing to install but Python:

```sh
git clone --depth 1 https://github.com/BIOSxDELIRIUM/records-and-proofs
cd records-and-proofs
python3 orthoplex/verify.py     # ends with THEOREM VERIFIED
```

## Working with AI agents

- [**ban-the-harm-not-the-tool**](https://github.com/BIOSxDELIRIUM/ban-the-harm-not-the-tool): what flat bans in instruction files cost, measured on rules from 186 projects
- [**snoring-or-cardiac-arrest**](https://github.com/BIOSxDELIRIUM/snoring-or-cardiac-arrest): do chatbots recognise cardiac arrest when it is described in everyday words?
- [**gpt-oss-tool-call-repair**](https://github.com/BIOSxDELIRIUM/gpt-oss-tool-call-repair): recovers gpt-oss tool calls that arrive as plain text

## What to trust

AI agents, mostly Anthropic's Claude, wrote the programs, proofs and texts here or helped to write them. The results have not been peer-reviewed. What stands behind them is the check in each repository: a Lean proof, an exact program or the raw data. Table records are best known values, not final ones, and other people beat them often.

Found a mistake? Please open an issue in that repository.
