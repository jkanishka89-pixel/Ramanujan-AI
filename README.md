# Ramanujan AI — The Partition Discovery Universe

A cosmic-themed Streamlit prototype focused on the integer partition function and Ramanujan's partition congruences.

## Modules
- Cosmic Observatory: overview and partition sequence chart.
- Partition Galaxy: exact p(n), unordered partition listing, and visual map.
- Congruence Explorer: tests p(5n+4) ≡ 0 (mod 5), p(7n+5) ≡ 0 (mod 7), and p(11n+6) ≡ 0 (mod 11).
- Pattern Telescope: sequence values, first differences, and congruence remainders.
- Allocation Studio: partitions as group-size patterns for identical items and unlabelled groups.
- Discovery Challenge: short interactive quiz.
- Mathematics & Sources: recurrence, implementation, references, and limitations.

## Run locally
1. Install Python 3.10 or later.
2. Extract this ZIP and open a terminal in the folder.
3. Run `pip install -r requirements.txt`
4. Run `streamlit run app.py`

## Deploy
Upload `app.py` and `requirements.txt` to a GitHub repository, then deploy that repository through Streamlit Community Cloud.

## Mathematical correctness
Partition numbers p(0) through p(500) are computed with Euler's generalized pentagonal-number recurrence using exact Python integers. The three congruences are tested over finite ranges. Finite tests illustrate, but do not prove, an infinite theorem.

Allocation Studio counts group-size patterns for identical items and unlabelled groups. It does not count assignments to named people or distinct locations.

## References
- S. Ramanujan, “Some properties of p(n), the number of partitions of n,” *Proceedings of the Cambridge Philosophical Society*, 19 (1918), 207–210.
- G. H. Hardy and S. Ramanujan, “Asymptotic formulae in combinatory analysis,” *Proceedings of the London Mathematical Society*, Series 2, 17 (1918), 75–115.
- NIST Digital Library of Mathematical Functions, Chapter 27, *Functions of Number Theory*.

Verify exact bibliographic records from a library catalogue or original publication before formal submission.

## Current scope
This is a working mathematical discovery prototype, not a trained AI model. The project name “Ramanujan AI” describes the interactive learning concept; the current implementation is a deterministic mathematical application.


## Display note
The Partition Galaxy computes the exact partition total p(n). To keep the
interactive list and plot responsive for larger selections, it displays up to
the first 5,000 enumerated partitions; the displayed count clearly indicates
when the list is truncated. Allocation Studio's range (1–25) remains below
that display limit.


## Partition Galaxy pagination
Partition Galaxy generates the complete set of partitions for every supported
selection (n = 1–35). Results are shown 100 at a time using a page selector.
The list and visual map use the same selected page, and the app checks that
the number generated equals the exact recurrence value p(n) before displaying
results. No 5,000-partition truncation remains.
