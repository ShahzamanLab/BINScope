import pandas as pd

from src.bin_lookup import lookup_multiple_bins

def classify_bins(bins, api_key, progress_callback=None):
    results = lookup_multiple_bins(
        bins,
        api_key,
        progress_callback
    )

    return pd.DataFrame(results)