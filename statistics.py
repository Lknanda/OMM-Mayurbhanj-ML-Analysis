import numpy as np
from scipy import stats

def gini_coefficient(values):
    """Calculate Gini coefficient for non-negative numeric observations."""
    x = np.asarray(values, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) == 0:
        return np.nan
    if np.any(x < 0):
        raise ValueError("Gini coefficient requires non-negative values.")
    if np.sum(x) == 0:
        return 0.0
    x = np.sort(x)
    n = len(x)
    return (2 * np.sum((np.arange(1, n + 1)) * x) / (n * np.sum(x))) - (n + 1) / n

def mann_whitney(x, y):
    return stats.mannwhitneyu(x, y, alternative="two-sided")

def kruskal_wallis(*groups):
    return stats.kruskal(*groups)

def chi_square(contingency):
    return stats.chi2_contingency(contingency)

def spearman(x, y):
    return stats.spearmanr(x, y, nan_policy="omit")
