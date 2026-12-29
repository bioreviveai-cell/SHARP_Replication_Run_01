from pathlib import Path
import json

import networkx as nx
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

SOURCE = ROOT / "references/original_repositories/Longevity-module/data/Gene_hallmarks.csv"
PPI = ROOT / "data/processed/ppi_2022_lcc.graphml"
OUT = ROOT / "data/processed"

df = pd.read_csv(SOURCE)
G = nx.read_graphml(PPI)
lcc_genes = set(G.nodes())

groups = sorted(set(df["aging_mechanisms_group"]) - {"other"})

membership_rows = []
summary_rows = []

for level in range(1, 6):
    selected = df[
        (df["confidence"] <= level)
        & (df["aging_mechanisms_group"] != "other")
    ]

    for group in groups:
        genes = set(
            selected.loc[
                selected["aging_mechanisms_group"] == group, "GeneId"
            ].dropna()
        )
        mapped = genes & lcc_genes

        summary_rows.append({
            "confidence_level": level,
            "hallmark": group,
            "unique_genes": len(genes),
            "genes_in_ppi_lcc": len(mapped),
            "genes_outside_ppi_lcc": len(genes - lcc_genes),
        })

        for gene in sorted(genes):
            membership_rows.append({
                "confidence_level": level,
                "hallmark": group,
                "gene": gene,
                "in_ppi_lcc": gene in lcc_genes,
            })

OUT.mkdir(parents=True, exist_ok=True)

pd.DataFrame(membership_rows).to_csv(
    OUT / "hallmark_gene_membership_by_confidence.csv", index=False
)
pd.DataFrame(summary_rows).to_csv(
    OUT / "hallmark_gene_summary_by_confidence.csv", index=False
)

metadata = {
    "source": str(SOURCE.relative_to(ROOT)),
    "network": str(PPI.relative_to(ROOT)),
    "confidence_rule": "confidence <= level",
    "excluded_group": "other",
    "network_filter": "intersection with PPI largest connected component",
    "confidence_levels": [1, 2, 3, 4, 5],
    "hallmark_groups": groups,
}

with open(OUT / "hallmark_gene_set_metadata.json", "w") as f:
    json.dump(metadata, f, indent=2)

print("Saved hallmark gene-set files:")
print(" - hallmark_gene_membership_by_confidence.csv")
print(" - hallmark_gene_summary_by_confidence.csv")
print(" - hallmark_gene_set_metadata.json")
print("\nSummary:")
print(pd.DataFrame(summary_rows).to_string(index=False))
