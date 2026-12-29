# Distance and Proximity Method Audit

## Source
Original repository: Longevity-module
Files inspected:
- Create_PPI_2022_distances.ipynb
- NetworkMetrics.py
- Drug_proximity.py

## Network construction
1. Load PPI_2022.csv.
2. Construct an undirected NetworkX graph using:
   - HGNC_Symbol.1
   - HGNC_Symbol.2
3. Remove self-loop edges.
4. Select the largest connected component.

## Verified network measurements
- CSV rows: 531,597
- Unique undirected edges after self-loop removal: 524,156
- LCC nodes: 18,208
- LCC edges: 524,155

Connected-component breakdown after self-loop removal:
- Total components: 15
- Largest component: 18,208 nodes
- One additional component: 2 nodes
- Isolated components: 13 (one node each)
- Nodes outside the LCC: 15

The earlier count of 2 represented only the non-isolated components.
NetworkX retains the 13 self-loop-only nodes as isolated nodes after
their self-loop edges are removed.

## Original distance calculation
The notebook calls:

    distances = metrics.all_pair_distances(G_sub)

The function:
- Uses NetworkX shortest_path_length.
- Selects weighted or unweighted calculation based on edge attributes.
- Uses multiprocessing with cpu_count() workers.
- Returns a nested dictionary of distances.
- Saves the result as data/PPI_2022_distances.pkl.

The PPI graph constructed in the notebook has no explicit weight assignment, so the inspected code selects unweighted shortest paths.

## Original proximity calculation
Drug_proximity.py loads the pickle and calls:

    metrics.proximity(
        G_sub,
        target_genes,
        module_longevity,
        D,
        degree_preserving='log_binning'
    )

The proximity function:
1. Computes observed average minimum shortest-path distance.
2. Randomizes both node sets while preserving degree distributions using logarithmic binning.
3. Calculates randomized proximity values.
4. Computes mean, standard deviation, z-score, and p-value.

The default number of randomization iterations is 1,000.

The distance lookup helper accesses individual values using D[n][m].
For each node in the first set, it finds the minimum distance to the second set, then averages those minima.

If the first set is empty, the original helper returns NaN through an empty-array mean. This behavior must be considered in any equivalent implementation.

## Environment constraints
Codespace inspection:
- Python: 3.14.2
- CPU: 2
- RAM: 7.8 GiB
- Available disk: 19 GiB
- NetworkX: not installed at time of inspection

The original nested dictionary has not been generated.

## Replication decision
Do not generate the full nested dictionary in this Codespace until memory feasibility is established.

A memory-mapped representation may be investigated as an alternative, but it must be validated against the original shortest-path and proximity calculations before being accepted.

No original upstream files have been modified.
