# Instrumental Variables Analysis: The Effect of 401(k) Participation on Wealth

## Research Question

Does participating in a 401(k) retirement plan increase an individual's net financial assets?

## Methodology

This project uses Instrumental Variables (IV) / Two-Stage Least Squares (2SLS) to estimate the causal effect of 401(k) participation on financial assets.

## Identification Strategy

- Treatment variable: 401(k) participation (`p401`)
- Outcome variable: Net financial assets (`nettfa`)
- Instrument: 401(k) eligibility (`e401`)

Eligibility is used as an instrument because it affects participation but should not directly affect financial assets except through participation.

## Current Progress

- Data loading completed
- Data exploration completed
- Variable identification completed

## Next Steps

- Exploratory data analysis
- OLS baseline model
- First-stage regression
- IV estimation
- Robustness checks