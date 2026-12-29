from pathlib import Path
import json

import networkx as nx
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
INPUT_FILE = (
    ROOT
    / "references"
    / "original_repositories"
    / "Longevity-module"
    / "data"
    / "PPI_2022.csv"
)

OUTPUT_DIR = ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"PPI input not found: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE)

    required_columns = {"HGNC_Symbol.1", "HGNC_Symbol.2"}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    graph = nx.from_pandas_edgelist(
        df,
        source="HGNC_Symbol.1",
        target="HGNC_Symbol.2",
    )

    csv_rows = len(df)
    nodes_before_loop_removal = graph.number_of_nodes()
    self_loops = list(nx.selfloop_edges(graph))
    graph.remove_edges_from(self_loops)

    components = list(nx.connected_components(graph))
    largest_component = max(components, key=len)
    lcc = graph.subgraph(largest_component).copy()

    measurements = {
        "input_file": str(INPUT_FILE.relative_to(ROOT)),
        "csv_rows": csv_rows,
        "nodes_before_self_loop_removal": nodes_before_loop_removal,
        "self_loop_edges_removed": len(self_loops),
        "nodes_after_self_loop_removal": graph.number_of_nodes(),
        "edges_after_self_loop_removal": graph.number_of_edges(),
        "connected_components": len(components),
        "lcc_nodes": lcc.number_of_nodes(),
        "lcc_edges": lcc.number_of_edges(),
        "nodes_outside_lcc": graph.number_of_nodes() - lcc.number_of_nodes(),
        "directed": lcc.is_directed(),
        "weighted": bool(nx.get_edge_attributes(lcc, "weight")),
    }

    output_file = OUTPUT_DIR / "ppi_2022_lcc.graphml"
    nx.write_graphml(lcc, output_file)

    report_file = OUTPUT_DIR / "ppi_network_measurements.json"
    report_file.write_text(
        json.dumps(measurements, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(measurements, indent=2))
    print(f"\nSaved graph: {output_file}")
    print(f"Saved measurements: {report_file}")


if __name__ == "__main__":
    main()
