# Source Repository Inventory

## Project reference
Paper: Network-driven discovery of repurposable drugs targeting hallmarks of aging
Authors: Gross et al.
Original implementation:
https://github.com/BnayaGross/Longevity-module

Related Python package:
https://github.com/BnayaGross/sharp-aging

## 1. Original implementation: Longevity-module

Purpose:
Contains the scripts, input data, and reference results used in the original paper.

### Input datasets
| File | Purpose | Repository status |
|---|---|---|
| data/PPI_2022.csv | Human protein-protein interaction network | Present |
| data/Gene_hallmarks.csv | Aging hallmark gene associations; OpenGenes source | Present |
| data/all_drugbank_drugs.csv | DrugBank drugs and targets | ZIP archive present; contents not yet inspected |
| data/age-related-changes.tsv | Aging-related expression changes for pAGE | Present |
| data/PPI_2022_distances.pkl | All-pairs shortest-path distances | Missing; generation required |

### CMap data
The README identifies four required files:
- compoundinfo_beta.txt
- geneinfo_beta.txt
- level5_beta_trt_cp_n720216x12328.gctx
- siginfo_beta.txt

The first two are present in the repository's CMap_data directory.
The large GCTX and siginfo files are described as external downloads.
Their availability in this replication environment is not yet verified.

### Main analysis scripts
- Drug_proximity.py: calculates drug-to-hallmark network proximity.
- Drug_proximity_multi_processing.py: parallelized proximity calculation.
- pAGE.ipynb: calculates pAGE.
- LCC significance.ipynb: evaluates hallmark module significance.
- Create_PPI_2022_distances.ipynb: generates the distance cache.

### Reference outputs
The folder "Proximity and pAGE results" contains drug evidence CSV files.
These will be treated as reference outputs for comparison, not as independently reproduced results.

### Author-reported software environment
Python 3.12.2.
The README describes the implementation as standalone and reports no special dependencies.

## 2. Related package: sharp-aging

Purpose:
A modular network- and transcriptomics-based drug prioritization framework.

Repository:
https://github.com/BnayaGross/sharp-aging

Pinned submodule revision:
a4b18789e10535a779582048f1c9fa94348719c4

Declared dependencies:
- numpy
- pandas
- networkx
- scipy
- scikit-learn
- statsmodels
- tqdm
- biopython

The package README documents installation and a minimal example.
Its equivalence to each original paper analysis step has not yet been established.

## 3. Replication principles

1. Preserve both upstream repositories without modifying their source files.
2. Use the original Longevity-module implementation as the primary reference for reproducing the paper.
3. Inspect the newer sharp-aging package separately.
4. Record missing data and computational requirements before running expensive analyses.
5. Compare reproduced results with the authors' reference outputs.
6. Distinguish technical smoke tests from final scientific replication results.

## 4. Outstanding verification

- Inspect the actual contents of the DrugBank ZIP archive.
- Determine whether the CMap GCTX and siginfo files are required for the planned replication scope.
- Inspect the distance-generation notebook and estimate its computational requirements.
- Inspect the original proximity and randomization implementations.
- Establish a reproducible Python environment after dependency inspection.
