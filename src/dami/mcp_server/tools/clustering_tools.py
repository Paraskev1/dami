"""Clustering tools."""

from mcp.types import ToolAnnotations

from dami.core import algorithms
from dami.core.data import load_table, numeric_columns, save_result

# Tool annotations: hints for MCP clients (for example, to auto-approve read-only tools).
# These tools write a result file in the workspace, but never change or delete existing data.
WRITES_RESULT = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True, open_world_hint=False)


def register(mcp) -> None:
    @mcp.tool(annotations=WRITES_RESULT)
    def kmeans(table: str, n_clusters: int = 3, random_state: int = 42) -> dict:
        """Group the rows of a table into clusters with the K-means algorithm.

        K-means finds compact, round clusters of similar size. It is fast, also on large tables.
        You must choose the number of clusters yourself (default 3): K-means does not detect it.
        All numeric columns are used as they are, without scaling, so a column with large values
        (such as income in EUR) weighs more than a column with small values (such as age).

        Args:
            table: Name of the table to cluster (for example "customers").
            n_clusters: Number of clusters to find (default 3).
            random_state: Seed for reproducible results.

        Returns:
            A result_id (use it to plot the clusters) and the size and centre of each cluster.
        """
        try:
            df = load_table(table)
            columns = numeric_columns(df)
            out = algorithms.kmeans(df[columns].to_numpy(), n_clusters=n_clusters, random_state=random_state)
            labels = out["labels"]
            result_id = save_result(df.assign(cluster=labels), table, "kmeans", {"k": n_clusters, "seed": random_state})
            return {
                "result_id": result_id,
                "algorithm": "K-means",
                "n_clusters": n_clusters,
                "inertia": round(out["inertia"], 2),
                "clusters": algorithms.cluster_summary(df, columns, labels),
            }
        except Exception as e:
            return {"error": f"K-means clustering failed: {e}"}

    @mcp.tool(annotations=WRITES_RESULT)
    def dbscan(table: str, eps: float = 0.5, min_samples: int = 5) -> dict:
        """Find clusters of any shape and mark noise points with the DBSCAN algorithm.

        DBSCAN groups points that lie close together in dense regions and marks isolated points as
        noise (cluster -1). It does not need the number of clusters, so it is also a way to find
        outliers. The numeric columns are standardized first, so eps is measured in standard
        deviations and not in the original units.

        Args:
            table: Name of the table to cluster (for example "sensors").
            eps: Neighbourhood radius on the standardized data (default 0.5). Smaller values give more noise points.
            min_samples: Minimum number of points that form a dense region (default 5).

        Returns:
            A result_id (use it to plot the clusters), the number of clusters, the number of noise
            points, the size and centre of each cluster and the values of the noise points.
        """
        try:
            df = load_table(table)
            columns = numeric_columns(df)
            out = algorithms.dbscan(df[columns].to_numpy(), eps=eps, min_samples=min_samples)
            labels = out["labels"]
            result_id = save_result(df.assign(cluster=labels), table, "dbscan", {"eps": eps, "min_samples": min_samples})
            noise = df[labels == -1]
            return {
                "result_id": result_id,
                "algorithm": "DBSCAN",
                "n_clusters": int(len(set(labels.tolist()) - {-1})),
                "n_noise_points": int(len(noise)),
                "clusters": algorithms.cluster_summary(df, columns, labels),
                "noise_points": noise[columns].round(3).values.tolist(),
                "parameters": {"eps": eps, "min_samples": min_samples},
            }
        except Exception as e:
            return {"error": f"DBSCAN clustering failed: {e}"}
