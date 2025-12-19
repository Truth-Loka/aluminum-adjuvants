# From Vaccine Safety Assessment to Narrative Reassurance

## Aluminum Vaccine Adjuvants and the Epistemic Fragility of Current Safety Frameworks

**Protocol Aurora – Quantitative and Epistemic Audit**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Open Science](https://img.shields.io/badge/Open-Science-blue.svg)](https://github.com/)

**Date:** December 2025  
**Author:** Alfredo De Joannon (Independent Researcher)  
**Status:** Open for Falsification & Peer Review

---

## Purpose of This Repository

This repository accompanies an open scientific analysis examining whether the pharmacokinetic frameworks used in the regulatory safety assessment of **aluminum-containing vaccine adjuvants** are epistemically and quantitatively fit for purpose.

This work **does not evaluate vaccine safety outcomes directly**.  
It evaluates whether the *tools used to assert safety* are empirically constrained or sustained by unverified assumptions.

---

## Core Findings (Summary)

The current safety assessment framework exhibits three convergent weaknesses:

1. **Biological Reductionism**  
   Established biological mechanisms relevant to particulate aluminum behavior are systematically excluded from pharmacokinetic modeling.

2. **Quantitative Fragility Under Stress Testing**  
   When applied to extreme but physiologically valid conditions (e.g. very low body mass), internal constraints—such as finite transferrin binding capacity—become mathematically explicit.

3. **Epistemic Verification Gap**  
   The critical early post-vaccination aluminum release fraction has never been directly measured in vivo, yet it underpins all downstream safety conclusions.

---

## Figures and Visual Materials

All figures supporting the analysis are provided in the `results/` directory.

They include:
- A conceptual summary of omitted biological variables
- Quantitative pharmacokinetic stress-test results
- A logical “pincer” illustrating the structural dilemma of current models
- Population-level risk stratification diagrams

Figure numbering and captions are defined in the accompanying PDF and may evolve across revisions.

---

## Repository Structure

aluminum-adjuvants/
├── README.md
├── LICENSE
├── docs/
│ ├── Full_Paper.pdf
│ ├── Technical_Summary.md
├── appendices/
│ ├── Appendix_A_Methodological_Note.md
│ ├── Appendix_B_Full_Python_Code.md
│ ├── Appendix_C_Sensitivity_Analysis.md
│ ├── Appendix_D_Literature_and_Data.md
│ ├── Appendix_E_Comparison_to_Regulatory_Models.md
│ └── Appendix_F_FAQ.md
├── code/
│ └── pk_model.py
├── data/
│ └── physiological_parameters.csv
└── results/
└── [figures]


---

## Reproducibility

All quantitative results presented in the accompanying analysis are reproducible using the deterministic pharmacokinetic model implemented in `code/pk_model.py` together with the physiological parameter table provided in `data/physiological_parameters.csv`.

Sensitivity analyses are performed by systematic variation of model parameters within conservative and physiologically plausible ranges, as documented in Appendix C.

---

## Supplementary Materials

Detailed methodological notes, code references, literature sources, and conceptual comparisons to existing regulatory models are provided in the appendices (Appendix A–F).

The full technical report (PDF) will be added to the `docs/` directory following final review.

---

## Citation

If you reference this work, please cite:

> De Joannon, A. (2025). *From Vaccine Safety Assessment to Narrative Reassurance: Aluminum Vaccine Adjuvants and the Epistemic Fragility of Current Safety Frameworks.* Protocol Aurora.

A DOI will be added upon Zenodo archiving.

---

## License

This work is licensed under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** license.


