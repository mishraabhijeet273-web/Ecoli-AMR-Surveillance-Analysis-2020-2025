# E. coli AMR surveillance analysis (2020–2025)

Abhijeet Mishra | 3rd Year Biotech Student from KIIT University

This project extends the original 2020–2024 descriptive analysis through 2025 using the November 2026 ECDC annual report. AI assistance supported numerical analysis and documentation. The 2026 release describes 2025 observations, not 2026 surveillance data.

## Main findings
171 exported records in the study period; 167 valid (97.66%), 4 missing (2.34%). All-year export: 714 records, 707 valid. No duplicate region-year keys. The mean changed from 54.11% in 2020 to 55.01% in 2025; a fixed panel of 27 regions followed a similar pattern. The 2025 official weighted value was 55.5%. The 2020 official value is from the earlier report; all later official estimates are from the 2026 release.

![Annual aggregate comparison](figures/Annual_Comparison.png)

![Reporting completeness](figures/Reporting_Completeness.png)

## Files
- [Research report](report/Ecoli_AMR_Research_Report.pdf)
- [Poster](report/Ecoli_AMR_Scientific_Poster.pdf)
- [Original Atlas CSV](data/Original_Atlas_Export.csv)
- [Annual summary](data/Annual_Atlas_Summary.csv)
- [Published aggregate indicator](data/Published_Aminopenicillin_Summary.csv)
- [Sensitivity figure](figures/Fixed_Panel_Comparison.png)
- [Calculation script](workflow/summarize.py)
- [Audit](portfolio/Final_Review.txt)

## Reproduce
Install the pandas version in workflow/requirements.txt and run `python workflow/summarize.py` to recreate the annual table. The official comparison is a separately transcribed source table, not recalculated from the Atlas file. Figures and documents are supplied as outputs.

## Limitations
One indicator, aggregate data only. Missing values are not zeros. No new statistical significance tests or patient-level, causal, laboratory or genomic conclusions. The 2026 joint WHO–ECDC report was not supplied. See the report for references and details.

## Sources
ECDC Atlas: https://atlas.ecdc.europa.eu/public/ (2 Dec 2026). EARS-Net annual report for 2025, published 2026, Table 8b, p. 31. Annual report for 2024, published 2025, Table 9b, p. 28 (2020 only).
