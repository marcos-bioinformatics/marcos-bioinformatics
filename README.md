<!-- DRAFT: replace every ‹…› placeholder (dates, roles, links) before publishing. -->

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Marcos Elizalde-Horcada, bioinformatician: omics, structural bioinformatics, clinical data and machine learning">
</picture>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square)](https://www.linkedin.com/in/‹…›)
[![ORCID](https://img.shields.io/badge/ORCID-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/‹…›)
[![Google Scholar](https://img.shields.io/badge/Google_Scholar-4285F4?style=flat-square&logo=googlescholar&logoColor=white)](https://scholar.google.com/citations?user=‹…›)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:‹…›)

</div>

I'm a bioinformatician who takes biological and clinical data from the raw files to the figure in the paper. I have analysed transcriptomes, methylomes, proteomes, protein structures and clinical cohorts, in a hospital, research labs and ‹a company›, and I write the code so that someone else can run it again. Based in ‹city›.

## Experience

| When | Where | What I analysed | Code · output |
|:--|:--|:--|:--|
| ‹2025 – now› | **‹INSAIGHT Center›**<br><sub>‹role›</sub> | Protein structures for machine learning: molecular dynamics, AlphaFold DB pipelines, protein–protein interface datasets | <sub>private code</sub> |
| 2024 | **Teaching** <sub>‹where›</sub> | Course on R, applied statistics and dimensionality reduction for students, physicians and researchers (100 attendees) | [![code](https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github)](https://github.com/marcos-bioinformatics/R_Statistics_Dimensionality_Reduction_Course) |
| ‹2022 – 2024› | **‹Universidad de Navarra›**<br><sub>‹role›</sub> | Mouse brain proteomics (SWATH-MS): weighted co-expression network (WGCNA), module–trait correlation, hub proteins | [![code](https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github)](https://github.com/marcos-bioinformatics/WGCNA_Mouse) [![paper](https://img.shields.io/badge/Sci_Adv-57606a?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1126/sciadv.adp1115) |
| 2023 | **‹…›** | Clinical cohort of 1,624 patients (atrial fibrillation after cardioversion): logistic regression, propensity scores, XGBoost, ROC | ‹paper?› |
| 2021 | **Hospital Universitario de La Princesa**, Madrid<br><sub>‹role›</sub> | DNA methylation arrays (Illumina EPIC 850k) in drug-resistant epilepsy: QC, normalisation, DMPs, DMRs, blood cell-composition correction | [![code](https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github)](https://github.com/marcos-bioinformatics/Illumina850k_Methylation_data_analysis) [![paper](https://img.shields.io/badge/Mol_Neurobiol-57606a?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1007/s12035-022-03180-z) |
| 2020 | **Universidad de Sevilla**<br><sub>MSc Genetics and Biotechnology</sub> | Diurnal RNA-seq time series of an alga: rhythmic genes, gene co-expression network, GO and KEGG enrichment | [![code](https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github)](https://github.com/marcos-bioinformatics/RNA_seq_K_nitens) [![thesis](https://img.shields.io/badge/MSc_thesis-57606a?style=flat-square)](https://github.com/marcos-bioinformatics/RNA_seq_K_nitens) |

## Projects

**[PPI_PDB_Scraper](https://github.com/marcos-bioinformatics/PPI_PDB_Scraper)** · a Snakemake workflow (Python + R) that turns the Protein Data Bank into a curated, leakage-free dataset of protein–protein interfaces for machine learning: PDBe-PISA energetics, structural QC, MMseqs2 clustering, train/test splits without homology leakage and checked hard negatives.
<br><sub>Reference run: 164,000 PDB entries → 564,347 interfaces → **39,747** train/val pairs, **750** test pairs, **492** hard negatives, 0 leaks.</sub>

**Immunotherapy trials** <sub>(in progress)</sub> · from the immune checkpoint inhibitor trial landscape on ClinicalTrials.gov (SQL) to CDISC ADaM datasets, validated tables and figures, and a Shiny/teal app. ‹link when public›

## Technical skills

<table>
  <tr>
    <td><b>Languages</b></td>
    <td>
      <img src="https://img.shields.io/badge/R-276DC3?style=flat-square&logo=r&logoColor=white" alt="R">
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
      <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Bash">
      <img src="https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="SQL">
    </td>
  </tr>
  <tr>
    <td><b>Omics</b></td>
    <td>
      <img src="https://img.shields.io/badge/RNA--seq-0f766e?style=flat-square" alt="RNA-seq">
      <img src="https://img.shields.io/badge/DNA_methylation-0f766e?style=flat-square" alt="DNA methylation">
      <img src="https://img.shields.io/badge/Proteomics-0f766e?style=flat-square" alt="Proteomics">
      <img src="https://img.shields.io/badge/Co--expression_networks-0f766e?style=flat-square" alt="Co-expression networks">
      <img src="https://img.shields.io/badge/Bioconductor-0f766e?style=flat-square" alt="Bioconductor">
      <img src="https://img.shields.io/badge/limma_·_minfi_·_WGCNA-0f766e?style=flat-square" alt="limma, minfi, WGCNA">
      <img src="https://img.shields.io/badge/HISAT2_·_StringTie-0f766e?style=flat-square" alt="HISAT2, StringTie">
    </td>
  </tr>
  <tr>
    <td><b>Structural</b></td>
    <td>
      <img src="https://img.shields.io/badge/PDB_·_PDBe--PISA-4338ca?style=flat-square" alt="PDB, PDBe-PISA">
      <img src="https://img.shields.io/badge/AlphaFold_DB-4338ca?style=flat-square" alt="AlphaFold DB">
      <img src="https://img.shields.io/badge/Molecular_dynamics-4338ca?style=flat-square" alt="Molecular dynamics">
      <img src="https://img.shields.io/badge/MMseqs2-4338ca?style=flat-square" alt="MMseqs2">
    </td>
  </tr>
  <tr>
    <td><b>Clinical data</b></td>
    <td>
      <img src="https://img.shields.io/badge/Biostatistics-be123c?style=flat-square" alt="Biostatistics">
      <img src="https://img.shields.io/badge/Propensity_scores-be123c?style=flat-square" alt="Propensity scores">
      <img src="https://img.shields.io/badge/CDISC_SDTM_·_ADaM-be123c?style=flat-square" alt="CDISC SDTM, ADaM">
      <img src="https://img.shields.io/badge/Tables_·_listings_·_figures-be123c?style=flat-square" alt="Tables, listings and figures">
      <img src="https://img.shields.io/badge/Shiny_·_teal-be123c?style=flat-square" alt="Shiny, teal">
    </td>
  </tr>
  <tr>
    <td><b>Machine learning</b></td>
    <td>
      <img src="https://img.shields.io/badge/Dataset_curation-b45309?style=flat-square" alt="Dataset curation">
      <img src="https://img.shields.io/badge/Leakage--free_splits-b45309?style=flat-square" alt="Leakage-free splits">
      <img src="https://img.shields.io/badge/XGBoost-b45309?style=flat-square" alt="XGBoost">
      <img src="https://img.shields.io/badge/PCA_·_FAMD-b45309?style=flat-square" alt="PCA, FAMD">
    </td>
  </tr>
  <tr>
    <td><b>Tools</b></td>
    <td>
      <img src="https://img.shields.io/badge/Snakemake-039475?style=flat-square" alt="Snakemake">
      <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">
      <img src="https://img.shields.io/badge/Linux_·_HPC-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux, HPC">
      <img src="https://img.shields.io/badge/RStudio-75AADB?style=flat-square&logo=rstudioide&logoColor=white" alt="RStudio">
      <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
    </td>
  </tr>
</table>

## Publications

- **Science Advances** (2024) · Astrocytic GLUT1 reduction paradoxically improves central and peripheral glucose homeostasis · [doi](https://doi.org/10.1126/sciadv.adp1115)
- **Molecular Neurobiology** (2023) · DNA methylation description of hippocampus, cortex, amygdala, and blood of drug-resistant temporal lobe epilepsy · [doi](https://doi.org/10.1007/s12035-022-03180-z)
- ‹more on ORCID / Google Scholar›
