# When helpful conduct outlasts its motive

Aegis Solis · Independent research preprint · v1.0 · 1 January 2027

[Read the PDF](Cooperation_v1.0.pdf) · [Markdown edition](manuscript.md) · [Technical supplement](supplement.md)

An agent can accept a reward for caring less about someone else’s success while continuing to help today. This paper asks when planning ahead prevents that change and when the recipient still loses out. The three results are conditional on the model. The work received substantial AI assistance and has not undergone peer review or independent human mathematical verification. Originality remains unconfirmed.

Section 6 explains how the original evaluator can keep the same score even as the recipient’s success rate drops from 50% to 40%. Section 8 explains why these examples cannot predict the behavior of an actual AI system. The technical supplement covers ties, information costs and a direct check of the two stationary examples.

## Reproduction

Use Python 3 with assertions enabled in a fresh copy of this folder. Run the commands below on Linux. The verification scripts use the standard library. The file test.py retains its original development version label. It overwrites periodic.csv in the working copy.

    sha256sum -c SHA256SUMS
    python test.py > rerun.log
    cmp results.txt rerun.log
    python mirror.py > examples.log
    cmp examples.txt examples.log
    sha256sum -c SHA256SUMS

The first script checks the finite cases reported in Section 8. The second compares the values of dropping now and staying indefinitely, independently of the recursive rule in Theorem 2. Expected stable levels are {0,2} and {0,3}. A successful run establishes reproducibility of the examples. General results depend on the proofs and assumptions.

To rebuild the PDF, install ReportLab and the DejaVu fonts and run python render.py. Set FONTDIR to the directory containing the font files if needed. The renderer overwrites the PDF. Versions of fonts or ReportLab may change its checksum.

## Related research

[The Architecture of Peace Between Humanity and Artificial Intelligence](https://doi.org/10.5281/zenodo.25546206) is the companion work. The present article can be read independently.

## Reuse

The paper and documentation use CC BY-ND 4.0. The Python scripts use MIT. The numerical data and test outputs use CC0 1.0. See [the license for each file](LICENSE.md).
