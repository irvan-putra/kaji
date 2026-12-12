# Rust bioinformatics from Python: Rust-Bio, SEGUL and BioForge

Page: <https://vanipy.com/kaji/rust-bioinformatics-from-python/>

Irvan sent <https://www.instagram.com/share/BAWe8ZCf3l> on 12 Dec 2026, an Instagram post by @viol.thebiologist (Viol Dhea Kharisma) titled "Era Python berakhir, anak bioinformatika pindah ke Rust?", and asked to add it to Kaji along with how to call the tools from Python. The share link redirects to <https://www.instagram.com/p/DguhZagmpYO/>. The post names three Rust tools, Rust-Bio, SEGUL and BioForge, and cites three PMIDs: 26446134, 38970356, 42841735. The caption and the cover slide were read; the carousel was not read slide by slide.

## What the page says

- Verified (post caption): it claims Rust finishes millions of atoms in five seconds where Python runs out of memory, that BioForge, SEGUL and Rust-Bio are built in Rust, and that Python stays the right tool for plots. Its own framing, kept as its claim.
- Verified (BioForge paper, PMID 42841735): 22 structures, 1,439 to 3,819,839 atoms, one CPU core. 9MJN (3.8M atoms) prepared in 5.1 s at 1.1 GB peak; PDBFixer failed at 273 GB; PDB2PQR is limited to under 100,000 atoms. Wall time scales as N^0.89 against N^1.17 (PDBFixer) and N^1.25 (PDB2PQR).
- Our reading: the post's benchmark is structure preparation by two Python programs, not a comparison of languages, so it argues for moving one hot loop to Rust and not for leaving Python. Every Python route on the page does exactly that.
- Verified: PMID 38970356 is a perspective piece about SEGUL by Chan Kin Onn, not SEGUL's own paper; SEGUL's paper is Handika and Esselstyn 2024, doi 10.1111/1755-0998.13964. Rust-Bio's paper is Köster 2016, Bioinformatics 32(3), 444-446.
- Rust-Bio, verified: crate `bio` 4.2.2 (12 Oct 2026), MIT, a library of sequence-analysis algorithms and data structures, no CLI and no file formats. Python: no official binding; `bioforma` 0.1.0a0 (uploaded 19 Apr 2023, PyO3 wrap of `bio` 1.6.0, wheels CPython 3.7-3.11). Run here: ORF finder example printed the three open reading frames; passing `str` instead of `bytes` raises `TypeError: argument 'sequence': 'str' object cannot be converted to 'PyBytes'`. Not run: a hand-written PyO3/maturin wrapper, and `rust-bio-tools` 0.42.2.
- SEGUL, verified: 0.25.0 (10 Nov 2026), MIT, GUI + CLI + Python library. `pysegul` 0.5.0 is official (wheels CPython 3.9-3.15). Run here: FASTA to PHYLIP conversion wrote `out/loci.phy` with the expected three taxa; `AlignmentSummary` returned a dict of paths and a JSON report (3 taxa, 12 sites, GC 0.472, 9 conserved, 3 variable, 0 informative). Error case: a wrong `input_fmt` raises `pyo3_runtime.PanicException`, which inherits from `BaseException`, so `except Exception` misses it; the CLI instead aborts with exit code -6 on the same two mistakes. The glibc Linux binary would not start on this machine (needs a newer glibc); the musl build ran.
- BioForge, verified: crate and CLI 0.4.1 (28 Mar 2026), MIT, WASM package and a browser app. No Python package; the PyPI name `bioforge` 10.0.0 is a different project. Run here through `subprocess`: `info` on 1CRN printed the structure to stdout and the human report to stderr; `repair` wrote a 327-atom PDB (nothing missing in 1CRN, so nothing rebuilt); a missing path exits 1 with `Error: Failed to open input file ...`. Not run: the WASM package from Python or Node, and a PyO3 wrapper.
- Five rules that held for all three: check the return code rather than the text, expect files and paths, catch `BaseException` around pyo3 wrappers, pin the version, keep the Rust boundary to one function.

## What was checked, and how

- The Instagram post was resolved from the share link to <https://www.instagram.com/p/DguhZagmpYO/> and read through its public page (caption and cover image) on 12 Dec 2026, because the post page itself is behind a login for anonymous fetches.
- The three abstracts came from Europe PMC (PMID lookups) and the SEGUL paper's citation from the project README; Crossref supplied the author of the perspective piece.
- Versions and dates came from crates.io, PyPI and the npm registry, and from the GitHub releases API for the SEGUL and BioForge binaries.
- All three examples were executed on 12 Dec 2026 in this environment: Python 3.10.12, Linux x86_64, pysegul 0.5.0, bioforma 0.1.0a0, SEGUL 0.25.0 (musl build), bioforge 0.4.1 (x86_64-unknown-linux-gnu). Outputs quoted on the page are the ones those runs printed.

## Not checked

- The carousel's other slides were not read.
- No benchmark was run; every timing and memory figure is the BioForge paper's.
- Nothing was compiled: no Rust toolchain here, so both PyO3 routes are described only.
- `bioforma` on Python 3.12+ is inferred from its wheel tags.
- The BioForge WASM package was downloaded and unpacked, not called.
- The SEGUL GUI was not installed; nothing was tested on Windows or macOS.
- `rust-bio-tools` was not built or run.

## Sources

- Viol Dhea Kharisma (@viol.thebiologist), Instagram post, "Era Python berakhir, anak bioinformatika pindah ke Rust?": <https://www.instagram.com/p/DguhZagmpYO/> (share link <https://www.instagram.com/share/BAWe8ZCf3l>), caption and cover slide read 12 Dec 2026.
- J. Köster, "Rust-Bio: a fast and safe bioinformatics library", Bioinformatics 32(3), 444-446, 2016, PMID 26446134, doi 10.1093/bioinformatics/btv573.
- Chan Kin Onn, "Next-generation bioinformatics: An ultrafast and user-friendly tool for phylogenomic data exploration", Molecular Ecology Resources, 2024, PMID 38970356, doi 10.1111/1755-0998.13993.
- H. Handika and J. A. Esselstyn, "SEGUL: Ultrafast, memory-efficient and mobile-friendly software for manipulating and summarizing phylogenomic datasets", Molecular Ecology Resources, 2024, e13964, doi 10.1111/1755-0998.13964.
- T. Kan et al., "BioForge: a fast and safe macromolecular structure preparation library in Rust", Bioinformatics, 2026, btag616, PMID 42841735, doi 10.1093/bioinformatics/btag616.
- crates.io (`bio`, `bio-forge`, `segul`, `rust-bio-tools`), PyPI (`bioforma`, `pysegul`, `bioforge`), npm (`bio-forge-wasm`), GitHub releases (SEGUL v0.25.0, BioForge v0.4.1), SEGUL documentation at <https://www.segul.app/docs/cli_gui>, BioForge at <https://github.com/TKanX/bio-forge> and <https://bio-forge.app>, all read 12 Dec 2026.
