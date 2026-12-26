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
        All numeric columns are standardized first (mean 0, standard deviation 1), so every column
        weighs the same. The cluster centres are reported in the original units.
       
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
            result_id = save_result(df.assign(cluster=labels), table, "kmeans", {"k": n_clusters, "seed": random_state, "scaled": True})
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

    @mcp.tool(annotations=ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False))
    def suggest_k(table: str, k_min: int = 2, k_max: int = 10) -> dict:
        """Suggest how many clusters to use with K-means for a table.

        Call this BEFORE kmeans whenever the user does not say how many clusters they want.
        It runs K-means for every k from k_min to k_max on the standardized numeric columns and
        reports the inertia (elbow method: look for the k after which it stops dropping fast) and
        the silhouette score (higher is better, between -1 and 1). Large tables are sampled.

        Args:
            table: Name of the table (for example "customers").
            k_min: Smallest number of clusters to try (default 2).
            k_max: Largest number of clusters to try (default 10).

        Returns:
            The inertia and silhouette score for each k, and the k with the best silhouette score (best_k).
        """
        try:
            df = load_table(table)
            columns = numeric_columns(df)
            out = algorithms.suggest_k(df[columns].to_numpy(), k_min=k_min, k_max=k_max)
            out.update({"table": table, "columns": columns, "rows": len(df)})
            return out
        except Exception as e:
            return {"error": f"suggest_k failed: {e}"}
