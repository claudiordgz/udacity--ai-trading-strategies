"""Find elbow point for clustering analysis."""
import numpy as np


def find_elbow_point(sse, k_range):
    """Find the optimal number of clusters using the elbow method.
    
    Args:
        sse: List of sum of squared errors for each k
        k_range: List of k values (number of clusters)
    
    Returns:
        tuple: (optimal_k, distances, k_normalized, sse_normalized)
    """
    # Normalize the SSE to a 0-1 scale
    sse = np.array(sse)
    sse_normalized = (sse - sse.min()) / (sse.max() - sse.min())

    # Normalize the k values to a 0-1 scale
    k = np.array(k_range)
    k_normalized = (k - k.min()) / (k.max() - k.min())

    # Compute the distances from the line connecting the first and last points
    distances = []
    for i in range(len(k_normalized)):
        p1 = np.array([k_normalized[0], sse_normalized[0]])
        p2 = np.array([k_normalized[-1], sse_normalized[-1]])
        p = np.array([k_normalized[i], sse_normalized[i]])
        dist = np.abs(np.cross(p2 - p1, p1 - p)) / np.linalg.norm(p2 - p1)
        distances.append(dist)
    # Find the index of the maximum curvature
    elbow_idx = np.argmax(distances)
    optimal_k = k_range[elbow_idx]
    print(f"Optimal number of clusters: {optimal_k}")
    return k_range[elbow_idx], distances, k_normalized, sse_normalized

