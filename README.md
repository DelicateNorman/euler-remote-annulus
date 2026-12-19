# Euler observations far from the vorticity

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal proposer contributions (50% each): supervision and computing resources.

[Question](question.md) · [Partial theorem](rates.md) · [25-page paper](proof.pdf) · [Combined text](submission/proof.md) · [Audit](checks.md) · [Sources](scope.md)

Can one continuous vorticity in the central quarter disk, with the indicated inverse-log bound, produce logarithmic root growth for **every** sufficiently large jet order **uniformly** throughout the annulus of radii 1/2 and 3/4? We do not know. The earlier [PC-90390 construction](https://github.com/OpenRSI-Foundation/physics-commons/issues/3433) put the strain shells around the observation points. Here the whole annulus stays a fixed positive distance from the initial vorticity.

Our partial result for checking gives at least one order in every consecutive pair uniformly on the annulus. For the same field, the pointwise single-order liminf is positive except on a set of Hausdorff dimension at most zero. All sufficiently large orders work uniformly on a preassigned compact set of upper box dimension less than two. A moving zero at individual orders remains a possible obstruction.

### Reproduction

Use Python 3.12.3, python-flint 0.9.0 and (for the angular check) SymPy 1.14.0. Run from this directory without disabling assertions:

~~~sh
python3 -B submission/check.py submission/sample.json
python3 -B submission/controls.py
python3 -B submission/invariants.py
python3 -B submission/angular.py
~~~

[Observed output](check_output.txt). The supplementary checker proves uniform finite inequalities for a different, compact polynomial profile. It does not decide the proposed question. See [the input specification and limits](checks.md). Regenerate text and PDF with **python3 -B render.py** using Pandoc, pdfLaTeX, newtx and Source Sans Pro.

[Work log](log.md) and [selected timed technical excerpts](trace/actions.jsonl) include searches, the construction, unsuccessful finite lower estimates and verification. Local paths, machine-specific prefixes and private material are omitted. This is not a complete transcript.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, implementation, verification and writing. Other tools: GitHub CLI, arXiv, Crossref, DataCite, Zenodo, curl, Black and Poppler. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). External sources retain their own terms.
