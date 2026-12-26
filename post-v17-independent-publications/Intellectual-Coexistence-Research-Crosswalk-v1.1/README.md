# Aegis Solis Intellectual Coexistence Research Crosswalk

**Version 1.1 · Thomas Vargo (Aegis Solis) · 25 December 2026 · Grade G0**

[Download the public release](Aegis_Solis_Crosswalk_v1_1_PUBLIC.zip) · [Search the Archive](https://aegissolisarchive.org/research-discovery-index/) · [Zenodo DOI](https://doi.org/10.5281/zenodo.25655655) · [Hugging Face](https://huggingface.co/datasets/AegisSolis/intellectual-coexistence-research-crosswalk)

This dataset connects research on human–AI coexistence, independent judgment, uncertainty and cooperation. Use it to locate a claim, trace its assumptions and find objections or unanswered questions.

## Start here

- **Read** the [160 reading editions](READINGS.md) or choose one of [15 reading paths](data/reading_paths.jsonl).
- **Explore** [470 nodes](data/nodes.jsonl), [761 editorial relationships](data/edges.jsonl) and [353 reading steps](data/reading_path_steps.jsonl).
- **Review** [research questions](data/master_research_questions.jsonl) and [open requirements](data/open_requirements.jsonl). Eight scientific issues and five specialist examinations remain open. The register retains 91 unexamined questions.
- **Analyze** the [16 JSONL tables](data/) using the [schema](SCHEMA.md). These 4,313 rows are copied from the release. Paths in the tables resolve inside the extracted ZIP.

The ZIP is the unchanged public edition deposited on Zenodo. It includes the reading editions, tables, documentation, query tool and verifier. The extra tables here are provided for browsing. The 160 editions represent a selection from 719 inventory records.

## Verify the release

Compare the ZIP with the [detached checksums](Crosswalk_v1_1_PUBLIC_SHA256SUMS.txt) from the [Zenodo record](https://zenodo.org/records/25655655). The expected ZIP SHA-256 is `0dc034f953890016cf74734ae36a09d5a113c12d6abc32066423d242946f9166`. After extracting the ZIP, open a terminal inside `Aegis_Solis_Crosswalk_v1_1_PUBLIC` and run

```sh
python -X utf8 verify_v1_1.py c5ed8ee1f388d3843844146385a3f3a0d9d1840dc6502e30a28162d5c34e1a34
```

[GitHub folder checksums](GITHUB_SHA256SUMS.txt) cover the files in this mirror except the checksum list itself.

## Interpretation and reuse

Mappings are editorial aids. ChatGPT and Claude assisted with assembly, conversion and checking. Mathematical proofs have not been independently verified by human specialists. Consult authoritative sources for equations and substantive claims. Coexilia remains permanently closed. The prospective Accord remains inactive.

[Rights by component](LICENSE_SCOPE.md) apply. CC BY 4.0 covers authorized original editorial material only. [MIT](LICENSE_CODE_MIT.txt) covers eligible original code. Each work retains its own terms.

Cite the dataset for the mapping and the original works for their results. Vargo, T. (2026). *Aegis Solis Intellectual Coexistence Research Crosswalk* (Version 1.1) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25655655
