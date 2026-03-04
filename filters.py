import pandas as pd

def apply_filters(state, start, end, status_filter, pm_filter):
    mask_dates_b = state.batches['planting_date'].between(pd.to_datetime(start), pd.to_datetime(end))
    batches = state.batches[mask_dates_b].copy()
    if status_filter:
        batches = batches[batches['status'].isin(status_filter)]
    if pm_filter:
        batches = batches[batches['packaging_material'].isin(pm_filter)]

    mask_dates_h = state.harvests['timestamp'].between(pd.to_datetime(start), pd.to_datetime(end))
    harvests = state.harvests[mask_dates_h].copy()
    if not batches.empty:
        harvests = harvests[harvests['batch_id'].isin(batches['batch_id'])]

    mask_dates_t = state.transfers['timestamp'].between(pd.to_datetime(start), pd.to_datetime(end))
    transfers = state.transfers[mask_dates_t].copy()
    if not batches.empty:
        transfers = transfers[transfers['batch_id'].isin(batches['batch_id'])]

    mask_dates_e = state.env['timestamp'].between(pd.to_datetime(start), pd.to_datetime(end))
    env = state.env[mask_dates_e].copy()
    if not batches.empty:
        env = env[env['batch_id'].isin(batches['batch_id'])]

    return batches, harvests, transfers, env
