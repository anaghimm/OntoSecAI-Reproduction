
# SWRL Rule 1 — Improvement and Evaluation

## Objective

Improve the precision of the original Supply Chain Poisoning rule by linking a specific library to a development compromise.

## Original Rule

Library(?L) ^
CompromisedDuringDevelopment(?C) ^
AMLA0011(?A)
->
IsThreatenedBy(?L, ?A)

**Identified issue:** The variable ?C is not connected to ?L, potentially producing overgeneralized threat associations.

## Improved Rule

Library(?L) ^
CompromisedDuringDevelopment(?C) ^
HasDevelopmentCompromise(?L, ?C) ^
AMLA0011(?A)
->
IsThreatenedBy(?L, ?A)

A new object property, HasDevelopmentCompromise, was introduced with:

- Domain: Library
- Range: CompromisedDuringDevelopment

## Experimental Results

| Test | Original Rule | Improved Rule |
|---|---|---|
| Library without a recorded compromise | Threat inferred | No threat inferred |
| Library with an explicit compromise relationship | Threat inferred | Threat inferred |

### Positive Test

An explicit relationship was added:

Pytorch HasDevelopmentCompromise Compromise

The improved rule inferred:

Pytorch IsThreatenedBy AML.A0011

**Result: PASS**

### Negative Test

TestLibrarySafe was created as a Library individual without a recorded development-compromise relationship.

The improved rule did not infer:

TestLibrarySafe IsThreatenedBy AML.A0011

**Result: PASS**

## Interpretation

The improved rule requires an explicit relationship between the library and a development compromise.

The controlled tests demonstrate that this change prevents the previously observed overgeneralization for the unlinked test library while preserving the expected inference for the linked library.

This improvement was validated on selected test individuals, not across every possible supply-chain attack scenario.
