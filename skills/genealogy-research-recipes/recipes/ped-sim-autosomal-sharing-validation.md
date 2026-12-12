---
id: "ped-sim-autosomal-sharing-validation"
title: "Validate a Ped-sim autosomal sharing simulation"
summary: "Check simulated autosomal sharing against the selected genetic map, theoretical expectations and observed data before using it in relationship estimates."
kind: "judgment"
scope: {"platforms": [], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "PED-SIM-AUTOSOMAL-SHARING-VALIDATION-01", "text": "Validate the simulation for the relationship and comparison you intend to use."}]
handoff: ["dna-comparison-controls", "unknown-parentage-wato"]
checked: null
checked_basis: null
capabilities: {"browse": ["Ped-sim documentation and research papers"], "local_script": ["run Ped-sim with synthetic pedigrees and compare autosomal sharing distributions"], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "DNA", "group": "DNA reasoning", "order": 205}
---

# Validate a Ped-sim autosomal sharing simulation

Use this when evaluating a simulated autosomal sharing distribution for a specified pedigree relationship. Validate the simulation for the relationship and comparison you intend to use.

## Define the simulation

Define the candidate relationship as a synthetic pedigree in Ped-sim, including the sexes on the connecting paths when using sex-specific recombination rates. Select and record the genetic map and crossover interference settings for each run. Keep runs with different settings distinguishable [S1] [S2] [S3].

## Check a parent–child control

Run a parent–child simulation with the same map and total-sharing convention planned for the comparison. Sum the chromosome spans from the matching sex-averaged map and reconcile that total with the simulated autosomal sharing before interpreting other relationships [S1] [S2] [S4].

## Compare with theory and measured data

Compare the simulated distribution for each specified relationship with relevant analytical expectations and observed sharing for the same relationship, such as the Shared cM Project. Align chromosome scope and measurement conventions before interpreting a difference in the distributions [S1] [S3].

Once the model is suitable for the comparison, use unusually discrepant self-reported values to flag entries for review. Check the relationship and reported cM for possible errors before excluding any observation [S1].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/ped-sim-autosomal-sharing-validation.md).
