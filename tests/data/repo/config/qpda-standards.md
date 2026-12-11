# QPDA standards

QPDA's own standards, in the structure of the rOpenSci statistical software standards. They are not part of rOpenSci's book. A review judges each standard of its part on its own: Y, N or NA. config/standards.tsv lists every standard with its line here or in the pinned rOpenSci copy in standards/.

## Provenance (PRV)

What the output records about each value and step.

- [**NRM-PRV-RAW**]{#NRM-PRV-RAW} *Unnormalised values are kept alongside normalised ones.*
  - Why: Checking a normalisation needs the values before it.
  - Typical N: The input matrix overwritten.

## Reproducibility (REP, candidate)

Whether a run can be repeated from what the tool records.

- [**UI-REP-EXPORT**]{#UI-REP-EXPORT} *Settings chosen in the interface can be rerun without the interface.*
  - Why: Choices made by clicking are lost.
  - Typical N: Settings only in the session.

## Uncertainty reporting (UNC, candidate)

Whether estimates come with their uncertainty.

- [**NRM-UNC-REPORT**]{#NRM-UNC-REPORT} *Reported uncertainty is calibrated and documented.*
  - Why: A p-value says nothing about precision.
  - Typical N: P-values only.
  - References: doi:10.1080/00031305.2016.1154108
