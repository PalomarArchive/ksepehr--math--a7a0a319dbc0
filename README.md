# Erdős problem 509 · finite disk covers

**[December 15 proof and provenance](https://github.com/ksepehr/math/tree/69f578d541d69413f6306ad288450d1cc31918af) · [Statement](Challenge.lean) · [Proof](Solution.lean) · [Metadata](formalization.yaml)**

For every nonconstant monic polynomial over the complex numbers, its closed unit sublevel set lies in a finite union of closed disks whose positive radii sum to at most two. No connectedness assumption is needed.

This branch is the self-contained Lean 4.37.1 port for independent verification. The [original proof](https://github.com/ksepehr/open-math-agents/blob/20df56514ddfece41847a827cc3bfc15aedffc86/proofs/Erdos509.erdos_509.lean) was submitted by [@ksepehr](https://github.com/ksepehr) in [PR #298833](https://github.com/lefttosolve2/open-math-agents/pull/298833) on December 15, 2026. The [GitHub workflow record](https://api.github.com/repos/lefttosolve2/open-math-agents/actions/runs/49591792993) identifies that exact commit at 16:38:14 UTC. That precedes the timestamp of [Leo Gao’s cited Lean revision](https://github.com/Leo66Gao/solved-conjectures/commit/46901c328b59c6b9a35af777ed603137c5d5496d) by 22 hours, 13 minutes and 47 seconds. The comparison dates those two records only.

## Reading the proof

The [argument guide](https://github.com/ksepehr/math/blob/69f578d541d69413f6306ad288450d1cc31918af/original/Guide.md) follows the original declaration names. The proof first derives a cover with budget twice the logarithmic capacity. It minimizes capacity with constraints on a centroid coordinate and the capacities of proper subfamilies. Vertical compression followed by enlargement strictly improves a putative extremizer while preserving those constraints. The resulting alternative gives the cover by induction. The monic polynomial sublevel set has capacity one.

## Relation to the original

The [catalogue statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/509.lean#L79-L86) allows a general index type for a summable family. This port uses the original finite witness and spells out every field of the cover. In particular the same closed balls, positive radii, summability and non-strict bound occur in both statements. The only additional condition on the witness is finiteness, which the proof supplies. No sharpness or bound on the number of disks is claimed here.

The port replaces the Formal Conjectures import with Mathlib, adds module headers and updates names and type elaboration for Lean 4.37.1. Challenge contains a deliberate placeholder. Solution imports only Mathlib, proves the statement independently of Challenge, and retains the source attributions.

## Reproduce

With elan installed, use the committed manifest and toolchain.

```sh
lake exe cache get
lake build Challenge Solution
printf 'import Solution\n#print axioms Erdos509.disk_cover\n' > Audit509.lean
lake env lean Audit509.lean
```

Expect only propext, Classical.choice and Quot.sound. For Comparator on a supported Linux host with bubblewrap, run `lake comparator --config comparator.json`. The [Palomar submission site](https://submit.palomar-registry.org/) has separate verification and registration steps.

OpenAI Codex (GPT-6.3 Astra for the initial development) produced the argument and formalization under @ksepehr’s direction. Codex also adapted and checked this port. See the metadata for scope, AI roles, related proofs and credits. Independent review is welcome.
