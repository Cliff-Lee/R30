You are working in Cliff Packman's Rule 30 repository.

Mission:
Begin a narrow, proof-oriented p=2 research stage. Do not edit the manuscript or
existing certified p=1 artifacts. Work only under research/p_block_lifting/.

Use the labels:
SOURCE
OBSERVED
CONJECTURED
PROVED
REFUTED

Primary targets:
1. Re-derive the p=2 left-column reconstruction formulas.
2. Build the p=2 block transducer for B_i(k) = (x_i^{2k}, x_i^{2k+1}) under B_0(k)=01.
3. Derive the defect evolution equations d_i^t = x_i^t xor x_i^{t+2}.
4. Run bounded SAT/BDD checks for eventual-zero left tails up to depth 200.

Read first:
- research/p_block_lifting/papers/kopra_2022_rle_arxiv.pdf
- research/p_block_lifting/papers/kopra_2023_rle_tcs.pdf
- research/p_block_lifting/papers/jen_1990_physicaD_landing.html or local PDF if added
- research/p_block_lifting/papers/rowland_2006_local_nested_structure.pdf
- research/p_block_lifting/papers/cervelle_formenti_guillon_2007_sofic_trace.pdf
- research/p_block_lifting/papers/cervelle_formenti_guillon_2010_ultimate_traces.pdf
- research/p_block_lifting/papers/gajardo_nesme_theyssier_2019_pre_expansivity.pdf
- research/p_block_lifting/papers/coven_pivato_yassawi_2005_odometers.pdf
- research/p_block_lifting/papers/martin_odlyzko_wolfram_1984_algebraic_properties.pdf
- research/p_block_lifting/papers/rowland_yassawi_2014_automatic_columns.pdf

Mathematical focus:
A. Kopra audit
   - isolate exactly where width w=2 enters for Rule 30;
   - record why the proof does not upgrade width-1 periodicity to width-2 periodicity;
   - test whether any step adapts when y = F^2 x.

B. Jen audit
   - re-derive Rule 90 power-of-two identity in your notation;
   - re-derive Proposition 3 as a table-based argument for Rule 30;
   - note clearly that Jen gives at-most-one periodic column, not none.

C. Rowland audit
   - extract the periodicity-propagation lemma in a machine-checkable form;
   - try to reinterpret it for the p=2 blocked-time system.

D. Symbolic p=2 stage
   - assume exact center trace 01 or 10 after preperiod removal;
   - define c_t = x_0^t, r_t = x_1^t, a_k = r_{2k};
   - derive left-column formulas symbolically and verify them three ways:
       1. Boolean derivation,
       2. exhaustive local truth-table checks,
       3. literal simulator checks.

E. Block transducer
   - define B_i(k) = (x_i^{2k}, x_i^{2k+1});
   - impose B_0(k)=01 or B_0(k)=10;
   - construct a finite-state transducer / automaton / BDD describing legal neighboring blocks;
   - analyze SCCs and whether any path yields an eventually-zero left initial tail.

F. Defect route
   - derive exact equations for d_i^t = x_i^t xor x_i^{t+2};
   - test whether d_0^t = 0 for all t forces eventual vanishing of d_1^t;
   - if false in unrestricted space-time diagrams, search for the weakest finite-left-boundary
     assumption under which it survives.

G. Bounded search
   - use SAT or BDD only to refute candidate lemmas or certify bounded nonexistence;
   - default depth is 200 unless changed explicitly;
   - emit checkable certificates for all UNSAT claims intended to survive beyond scratch work.

Required outputs:
- research/p_block_lifting/problem_reformulation.md
- research/p_block_lifting/literature_targets.md
- research/p_block_lifting/notes/kopra_width2_audit.md
- research/p_block_lifting/notes/jen_rule30_audit.md
- research/p_block_lifting/notes/rowland_periodicity_propagation.md
- research/p_block_lifting/notes/trace_vocabulary.md
- research/p_block_lifting/notes/p2_reconstruction.tex
- research/p_block_lifting/notes/defect_equations.tex
- research/p_block_lifting/notes/block_transducer_spec.md
- research/p_block_lifting/experiments/p2_reconstruction_check.py
- research/p_block_lifting/experiments/build_block_transducer.py
- research/p_block_lifting/experiments/derive_defect_eq.py
- research/p_block_lifting/experiments/check_eventual_zero_tail.py
- research/p_block_lifting/experiments/check_lifting_candidates.py
- research/p_block_lifting/certs/README.md
- research/p_block_lifting/tests/test_p2_reconstruction.py
- research/p_block_lifting/tests/test_defect_eq.py
- research/p_block_lifting/tests/test_block_transducer.py
- research/p_block_lifting/stage_summary.md

Standards:
- Distinguish rigorously between SOURCE / OBSERVED / CONJECTURED / PROVED / REFUTED.
- Prefer compact symbolic derivations over brute force.
- Every equation claim must be independently checked.
- Every bounded impossibility claim must record the exact bound, encoding, solver, seed, and certificate path.
