<!-- DRAFT: replace every ‹…› placeholder (dates, roles, links) before publishing. -->

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Marcos Elizalde-Horcada, bioinformatics scientist: omics, structural bioinformatics and clinical data">
</picture>

<!-- ORCID: replace ‹…› with the iD (0000-0000-0000-0000) once the account exists. -->
[![ORCID](https://img.shields.io/badge/ORCID-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/‹…›)
[![Email](https://img.shields.io/badge/marcos.elizaldeh@gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:marcos.elizaldeh@gmail.com)

</div>

I'm a bioinformatics scientist who takes biological and clinical data from the raw files to the figure in the paper. I have analysed transcriptomes, methylomes, proteomes, microbiomes, protein structures and clinical cohorts, in a hospital, research labs and ‹a company›, and I write the code so that someone else can run it again. Based in ‹city›.

## Experience

<table>
  <tr>
    <td><small><small>2025&nbsp;–&#8288;&nbsp;now</small></small></td>
    <td><small><small><b>InsAIght S.L.</b><br><sub>Head of Data Science</sub></small></small></td>
    <td><small><small>Protein structures for machine learning: molecular dynamics, AlphaFold DB, Foldseek, protein–protein interface datasets, SKEMPI. HPC at scale with SLURM (MareNostrum 5, Dardel)</small></small></td>
    <td><small><small><sub>private code</sub></small></small></td>
  </tr>
  <tr>
    <td><small><small>2021&nbsp;–&#8288;&nbsp;2024</small></small></td>
    <td><small><small><b>IRB CatSud</b> (formerly IISPV)<br><sub>Head of Bioinformatics</sub></small></small></td>
    <td><small><small>Multi-omic data analysis (transcriptomics, epigenomics, microbiome, proteomics). Clinical analysis of patient cohorts (head and neck cancer, NASH, stroke, HIV, obesity). Training of students, clinicians and researchers in R and basic statistics</small></small></td>
    <td><small><small><a href="https://github.com/marcos-bioinformatics/R_Statistics_Dimensionality_Reduction_Course"><img src="https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github" alt="code"></a> <a href="https://doi.org/10.1186/s10020-026-01575-5"><img src="https://img.shields.io/badge/Mol_Med-57606a?style=flat-square&logo=doi&logoColor=white" alt="paper"></a> <a href="https://doi.org/10.3390/biomedicines11061578"><img src="https://img.shields.io/badge/Biomedicines-57606a?style=flat-square&logo=doi&logoColor=white" alt="paper"></a></small></small></td>
  </tr>
  <tr>
    <td><small><small>2022&nbsp;–&#8288;&nbsp;2024</small></small></td>
    <td><small><small><b>CIMA</b><br><sub>Collaboration</sub></small></small></td>
    <td><small><small>Mouse brain proteomics (SWATH-MS): weighted co-expression network (WGCNA), module–trait correlation, hub proteins</small></small></td>
    <td><small><small><a href="https://github.com/marcos-bioinformatics/WGCNA_Mouse"><img src="https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github" alt="code"></a> <a href="https://doi.org/10.1126/sciadv.adp1115"><img src="https://img.shields.io/badge/Sci_Adv-57606a?style=flat-square&logo=doi&logoColor=white" alt="paper"></a></small></small></td>
  </tr>
  <tr>
    <td><small><small>2021</small></small></td>
    <td><small><small><b>Hospital Universitario de La Princesa</b>, Madrid<br><sub>Bioinformatics Scientist</sub></small></small></td>
    <td><small><small>Drug-resistant epilepsy. DNA methylation arrays (Illumina EPIC 850k): QC, normalisation, DMPs, DMRs, blood cell-composition correction. RNA-seq: count-matrix preprocessing, differential expression (DESeq2) and drug repurposing</small></small></td>
    <td><small><small><a href="https://github.com/marcos-bioinformatics/Illumina850k_Methylation_data_analysis"><img src="https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github" alt="code"></a> <a href="https://doi.org/10.1007/s12035-022-03180-z"><img src="https://img.shields.io/badge/Mol_Neurobiol-57606a?style=flat-square&logo=doi&logoColor=white" alt="paper"></a> <a href="https://doi.org/10.1016/j.ejphar.2025.178146"><img src="https://img.shields.io/badge/Eur_J_Pharmacol-57606a?style=flat-square&logo=doi&logoColor=white" alt="paper"></a></small></small></td>
  </tr>
  <tr>
    <td><small><small>2020</small></small></td>
    <td><small><small><b>Universidad de Sevilla</b><br><sub>MSc Genetics and Biotechnology</sub></small></small></td>
    <td><small><small>MSc thesis: diurnal RNA-seq time series of an alga: rhythmic genes, RNA-seq preprocessing with HISAT2, gene co-expression network, GO and KEGG enrichment</small></small></td>
    <td><small><small><a href="https://github.com/marcos-bioinformatics/RNA_seq_K_nitens"><img src="https://img.shields.io/badge/code-1f6feb?style=flat-square&logo=github" alt="code"></a> <a href="https://github.com/marcos-bioinformatics/RNA_seq_K_nitens"><img src="https://img.shields.io/badge/MSc_thesis-57606a?style=flat-square" alt="thesis"></a></small></small></td>
  </tr>
</table>

## Projects

**[PPI_bonds_tool](https://github.com/marcos-bioinformatics/PPI_bonds_tool)** <sub>(coming soon)</sub> · explainable geometric annotation of protein–protein interfaces in mmCIF files: for every contact between two chains it reports the rule that matched, the measured geometry, the thresholds and the margin, keeps near misses, and exports contact tables, sequence-aligned masks for machine learning, an HTML report and PyMOL/ChimeraX scripts. Benchmarked against Arpeggio and PLIP on SKEMPI 2.0, and against PISA on Docking Benchmark 5.5.

**[AFDB_curated_structures](https://github.com/marcos-bioinformatics/AFDB_curated_structures)** <sub>(coming soon)</sub> · a pipeline that builds a non-redundant, high-confidence dataset of protein structures from AlphaFold DB v6 for training models. It starts from the AFDB clusters of Barrio-Hernández et al. (2023), built with MMseqs2 and Foldseek, keeps the very-high-confidence clusters, takes up to K models per cluster and describes every model (pLDDT, PAE, secondary structure, compactness), keeping the cluster id for cluster-aware splits.

**[PPI_PDB_scraper](https://github.com/marcos-bioinformatics/PPI_PDB_scraper)** · a Snakemake workflow (Python + R) that turns the Protein Data Bank into a curated, leakage-free dataset of protein–protein interfaces for machine learning: PDBe-PISA energetics, structural QC, MMseqs2 clustering, train/test splits without homology leakage and checked hard negatives.
<br><sub>Reference run: 164,000 PDB entries → 564,347 interfaces → **39,747** train/val pairs, **750** test pairs, **492** hard negatives, 0 leaks.</sub>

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
      <img src="https://img.shields.io/badge/Microbiome-0f766e?style=flat-square" alt="Microbiome">
      <img src="https://img.shields.io/badge/Co--expression_networks-0f766e?style=flat-square" alt="Co-expression networks">
    </td>
  </tr>
  <tr>
    <td><b>Structural</b></td>
    <td>
      <img src="https://img.shields.io/badge/PDB_·_PDBe--PISA-4338ca?style=flat-square" alt="PDB, PDBe-PISA">
      <img src="https://img.shields.io/badge/AlphaFold_DB-4338ca?style=flat-square" alt="AlphaFold DB">
      <img src="https://img.shields.io/badge/AMBER-4338ca?style=flat-square" alt="AMBER">
      <img src="https://img.shields.io/badge/SKEMPI-4338ca?style=flat-square" alt="SKEMPI">
    </td>
  </tr>
  <tr>
    <td><b>Clinical data</b></td>
    <td>
      <img src="https://img.shields.io/badge/Biostatistics-be123c?style=flat-square" alt="Biostatistics">
      <img src="https://img.shields.io/badge/Clinical_data_analysis-be123c?style=flat-square" alt="Clinical data analysis">
      <img src="https://img.shields.io/badge/Shiny-be123c?style=flat-square" alt="Shiny">
    </td>
  </tr>
  <tr>
    <td><b>Tools</b></td>
    <td>
      <img src="https://img.shields.io/badge/Snakemake-039475?style=flat-square" alt="Snakemake">
      <img src="https://img.shields.io/badge/Cytoscape-F7931E?style=flat-square" alt="Cytoscape">
      <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">
      <img src="https://img.shields.io/badge/Linux_·_HPC-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux, HPC">
      <img src="https://img.shields.io/badge/RStudio-75AADB?style=flat-square&logo=rstudioide&logoColor=white" alt="RStudio">
      <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
    </td>
  </tr>
</table>

## Publications

- Flores-Piñas M, …, **Elizalde-Horcada M**, et al. Elucidating the mechanism underlying incomplete immune recovery in people living with HIV through CD4⁺ and CD8⁺ T cell multi-omics. *Molecular Medicine* 32:186 (2026). [doi](https://doi.org/10.1186/s10020-026-01575-5)
- Sánchez-Jiménez P, …, **Elizalde-Horcada M**, et al. Transcriptomic profiling unveils novel therapeutic options for drug-resistant temporal lobe epilepsy. *European Journal of Pharmacology* 1006:178146 (2025). [doi](https://doi.org/10.1016/j.ejphar.2025.178146)
- Ardanaz CG, …, **Elizalde-Horcada M**, et al. Astrocytic GLUT1 reduction paradoxically improves central and peripheral glucose homeostasis. *Science Advances* 10(42):eadp1115 (2024). [doi](https://doi.org/10.1126/sciadv.adp1115) · [code](https://github.com/marcos-bioinformatics/WGCNA_Mouse)
- Flores A, **Elizalde-Horcada M**, et al. Predicting recanalization failure with conventional devices during endovascular treatment related to vessel occlusion. *Stroke: Vascular and Interventional Neurology* 4(5):e001371 (2024). [doi](https://doi.org/10.1161/SVIN.124.001371)
- Peña KB, Riu F, Hernández A, Guilarte C, **Elizalde-Horcada M**, Parada D. Study of liquid-based cytology using next-generation sequencing as a liquid biopsy application in patients with advanced oncological disease. *Biomedicines* 11(6):1578 (2023). [doi](https://doi.org/10.3390/biomedicines11061578)
- Sánchez-Jiménez P, **Elizalde-Horcada M**, et al. DNA methylation description of hippocampus, cortex, amygdala, and blood of drug-resistant temporal lobe epilepsy. *Molecular Neurobiology* 60(4):2070–2085 (2023). [doi](https://doi.org/10.1007/s12035-022-03180-z) · [code](https://github.com/marcos-bioinformatics/Illumina850k_Methylation_data_analysis)
