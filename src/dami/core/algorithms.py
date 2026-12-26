"""Clustering and outlier detection, as plain functions (no LLM, no MCP)."""

import numpy as np
import pandas as pd
from sklearn.cluster import DBSCAN, KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor


def kmeans(data: np.ndarray, n_clusters: int = 3, random_state: int = 42) -> dict:
    scaled = StandardScaler().fit_transform(data)  # every column weighs the same, like in dbscan
    model = KMeans(n_clusters=n_clusters, random_state=random_state, n_init=10)
    labels = model.fit_predict(scaled)
    return {
        "labels": labels,
        "centroids": model.cluster_centers_,  # in standardized units
        "inertia": float(model.inertia_),  # in standardized units
    }


def dbscan(data: np.ndarray, eps: float = 0.5, min_samples: int = 5) -> dict:
    scaled = StandardScaler().fit_transform(data)
    labels = DBSCAN(eps=eps, min_samples=min_samples).fit_predict(scaled)
    return {"labels": labels}


def cluster_summary(df: pd.DataFrame, columns: list[str], labels: np.ndarray) -> list[dict]:
    """Size and centre of each cluster, in the original units of the data."""
    summary = []
    for label in sorted(set(labels.tolist())):
        part = df.loc[labels == label, columns]
        summary.append(
            {
                "cluster": int(label),
                "size": int(len(part)),
                "center": {c: round(float(part[c].mean()), 3) for c in columns},
            }
        )
    return summary


def detect_outliers(data: np.ndarray, method: str = "isolation_forest", contamination: float = 0.01) -> np.ndarray:
    """Return a boolean array: True where a row is an outlier.

    The columns are standardized first, so every column weighs the same.
    Both methods flag about `contamination` x rows rows as outliers.
    """
    scaled = StandardScaler().fit_transform(data)
    if method == "isolation_forest":
        return IsolationForest(contamination=contamination, random_state=42).fit_predict(scaled) == -1
    if method == "lof":
        return LocalOutlierFactor(n_neighbors=20, contamination=contamination).fit_predict(scaled) == -1
    raise ValueError(f"Unknown method '{method}'. Use 'isolation_forest' or 'lof'.")

def suggest_k(data: np.ndarray, k_min: int = 2, k_max: int = 10, random_state: int = 42, max_rows: int = 20000) -> dict:
    """Try K-means for k_min..k_max on standardized data and score every k."""
    scaled = StandardScaler().fit_transform(data)
    sampled = len(scaled) > max_rows
    if sampled:
        rng = np.random.default_rng(random_state)
        scaled = scaled[rng.choice(len(scaled), max_rows, replace=False)]
    k_max = min(k_max, len(scaled) - 1)
    scores = []
    for k in range(k_min, k_max + 1):
        model = KMeans(n_clusters=k, random_state=random_state, n_init=10).fit(scaled)
        silhouette = silhouette_score(
            scaled, model.labels_, sample_size=min(5000, len(scaled)), random_state=random_state
        )
        scores.append({"k": k, "inertia": round(float(model.inertia_), 1), "silhouette": round(float(silhouette), 3)})
    best = max(scores, key=lambda s: s["silhouette"])
    return {"scores": scores, "best_k": best["k"], "sampled_rows": max_rows if sampled else None}