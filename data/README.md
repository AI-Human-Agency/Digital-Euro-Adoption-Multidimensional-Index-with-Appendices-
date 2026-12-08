# Appendix C. Datasheets

[← Back to paper](../PAPER.md)

This folder holds the data behind the Digital Euro Comparative Adoption Readiness Index, as CSV files (UTF-8, comma-separated, decimal point). Each datasheet in the dissertation's Appendix C corresponds to one file below.

Missing values are left empty. In the calculations they are replaced by the Eurozone average of the available values (see Section 4.2.1 of the paper).

## Raw data

| Datasheet | File | Source | Content |
|:-:|:--|:--|:--|
| 2 | [`raw/V01_digital_skills_and_literacy.csv`](raw/V01_digital_skills_and_literacy.csv) | Figure 11, DESI 2022 (European Commission, 2022a) | Individuals with basic or above-basic overall digital skills (score) |
| 3 | [`raw/V02_financial_literacy.csv`](raw/V02_financial_literacy.csv) | P55, Flash Eurobarometer 525 (European Commission, 2023a) | Share of respondents with low / medium / high financial literacy (%) |
| 4 | [`raw/V03_cbdc_awareness.csv`](raw/V03_cbdc_awareness.csv) | Q8, Flash Eurobarometer 509 (European Commission, 2022b) | Awareness of discussions on a digital euro (% of respondents per answer) |
| 5 | [`raw/V04_digitalization_of_economy.csv`](raw/V04_digitalization_of_economy.csv) | Figure 43, DESI 2022 (European Commission, 2022a) | Integration of digital technology score |
| 6 | [`raw/V05_user_bank_access.csv`](raw/V05_user_bank_access.csv) | SSI (European Central Bank, 2023) | Number of bank offices |
| 7 | [`raw/V06_financial_inclusion_depth.csv`](raw/V06_financial_inclusion_depth.csv) | Table B.1, Global Findex 2021 (Demirgüç-Kunt et al., 2022) | Account ownership, % of population aged 15+ |
| 8 | [`raw/V07_size_of_informal_economy.csv`](raw/V07_size_of_informal_economy.csv) | Appendix E (Asllani et al., 2022) | Informal economy, % of GDP (MIMIC estimate, 2021–2022) |
| 9 | [`raw/V08_digital_infrastructure_connectivity.csv`](raw/V08_digital_infrastructure_connectivity.csv) | Figure 14, DESI 2022 (European Commission, 2022a) | Broadband connectivity score |
| 10 | [`raw/V09_digital_financial_ecosystem_inclusivity.csv`](raw/V09_digital_financial_ecosystem_inclusivity.csv) | Figure 15 (Theal & Dvorak, 2024) | Digital Financial Ecosystem Inclusivity Index |
| 11 | [`raw/V10_digital_public_services.csv`](raw/V10_digital_public_services.csv) | Figure 66, DESI 2022 (European Commission, 2022a) | DESI e-government score (2022) |
| 12 | [`raw/V11_payment_method_preferences.csv`](raw/V11_payment_method_preferences.csv) | Chart 19, SPACE 2022 (European Central Bank, 2022) | Card or other cashless payment as preferred instrument (%) |
| 13 | [`raw/V12_cryptocurrency_usage.csv`](raw/V12_cryptocurrency_usage.csv) | Q3, Flash Eurobarometer 509 (European Commission, 2022b) | Current or past ownership of cryptocurrencies (%) |
| 14 | [`raw/V13_trust_in_eu_institutions.csv`](raw/V13_trust_in_eu_institutions.csv) | Figure 3, WP 03/2023 (Rodríguez-Pose et al., 2023) | Minimum % of votes for Eurosceptic parties (2000–2022) |
| 15 | [`raw/V14_exposure_to_banking_risk.csv`](raw/V14_exposure_to_banking_risk.csv) | SUP (European Central Bank, 2025) | Liquidity coverage ratio of significant institutions (%) |
| 16 | [`raw/V15_cybersecurity_protection.csv`](raw/V15_cybersecurity_protection.csv) | p. 38, Global Cybersecurity Index 2024 (International Telecommunication Union, 2024) | GCI 2024 tier (T1 = role-modeling … T5 = building) |
| 17 | [`raw/V16_user_security_concerns.csv`](raw/V16_user_security_concerns.csv) | QB3, Eurobarometer 518 (European Commission, 2021) | Item as labeled in the source datasheet: “Use of personal data and information by companies or public authorities” |
| 18 | [`raw/V17_user_privacy_concerns.csv`](raw/V17_user_privacy_concerns.csv) | QB3, Eurobarometer 518 (European Commission, 2021) | Item as labeled in the source datasheet: “Cyberattacks and cybercrimes such as theft or abuse of personal data, ransomware (malicious software), or phishing” |
| 19 | [`raw/gdp_and_gdp_per_capita_2024.csv`](raw/gdp_and_gdp_per_capita_2024.csv) | Eurostat (2025a, 2025b) | GDP (million euros) and GDP per capita (euros), 2024 |

## Processed data

| Datasheet | File | Content |
|:-:|:--|:--|
| 1 | [`processed/normalized_indicators.csv`](processed/normalized_indicators.csv) | All 17 indicators normalized to the 1–100 scale (min–max), after inversion of negatively correlated indicators and imputation of missing values |
| 20–24 | [`processed/dimension_and_final_scores.csv`](processed/dimension_and_final_scores.csv) | Dimension (sub-index) scores D1–D4 and the final index score, arithmetic aggregation |
| Table 3 | [`processed/final_index_scores_as_reported.csv`](processed/final_index_scores_as_reported.csv) | Final scores and ranks under arithmetic and geometric aggregation, as reported in the paper |

## Indicator–dimension mapping

| Dimension | Indicators (columns in `normalized_indicators.csv`) |
|:--|:--|
| D1 – Digital Readiness and Capabilities | V1–V4 |
| D2 – Access and Infrastructure | V5–V9 |
| D3 – Digital Behavior and Preferences | V10–V12 |
| D4 – Security and Trust | V13–V17 |

Full source references are in the [paper's reference list](../PAPER.md#references).
