"""Plot optimal cluster point visualization."""
import matplotlib.pyplot as plt
import numpy as np
from .find_elbow_point import find_elbow_point


def plot_optimal_cluster_point(sse, k_range):
    """Plot elbow method visualization with optimal cluster point.
    
    Args:
        sse: List of sum of squared errors for each k
        k_range: List of k values (number of clusters)
    """
    optimal_k, distances, k_normalized, sse_normalized = find_elbow_point(sse, k_range)
    plt.figure(figsize=(10, 5))

    # Plotting the first subplot (Elbow Method)
    plt.subplot(1, 2, 1)
    plt.plot(k_range, sse, marker='o')
    plt.title('Elbow Method')
    plt.xlabel('Number of Clusters')
    plt.ylabel('Sum of Squared Errors')
    plt.grid(True)
    
    # Plotting the second subplot (Normalized SSE and Distances)
    plt.subplot(1, 2, 2)
    plt.plot(k_normalized, sse_normalized, marker='o', label='Normalized SSE')
    plt.plot([0, 1], [sse_normalized[0], sse_normalized[-1]], 'r--', label='Reference Line')
    
    # Calculating and plotting lines to extend to the reference line
    for i in range(len(k_normalized)):
        p1 = np.array([0, sse_normalized[0]])  # Start of the reference line
        p2 = np.array([1, sse_normalized[-1]])  # End of the reference line
        p = np.array([k_normalized[i], sse_normalized[i]])
        
        # Vector between p1 and p2
        vec_p1p2 = p2 - p1
        
        # Vector between p1 and p
        vec_p1p = p - p1
        
        # Project vec_p1p onto vec_p1p2
        scalar_proj = np.dot(vec_p1p, vec_p1p2) / np.dot(vec_p1p2, vec_p1p2)
        projected_point = p1 + scalar_proj * vec_p1p2
        
        plt.plot([k_normalized[i], projected_point[0]], [sse_normalized[i], projected_point[1]], 'k:', alpha=0.7)
    
    # Highlighting the elbow point
    elbow_index = np.argmax(sse_normalized)
    plt.scatter(k_normalized[elbow_index], sse_normalized[elbow_index], color='red', label='Elbow Point')
    
    plt.title('Normalized SSE and Errors')
    plt.xlabel('Normalized Number of Clusters')
    plt.ylabel('Normalized Sum of Squared Errors')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

