"""Backward compatibility shim - imports from shared.util."""
# This file provides backward compatibility for existing code
# New code should use: from shared.util import ...
from .util import (
    create_hist_prices,
    compute_returns,
    compute_BM_Perf,
    compute_strat_perf,
    calculate_rsi,
    find_elbow_point,
    plot_optimal_cluster_point,
)

__all__ = [
    'create_hist_prices',
    'compute_returns',
    'compute_BM_Perf',
    'compute_strat_perf',
    'calculate_rsi',
    'find_elbow_point',
    'plot_optimal_cluster_point',
]
