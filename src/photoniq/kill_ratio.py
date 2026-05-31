"""Yield impact calculator for PhotonIQ."""
import numpy as np

def estimate_yield_impact(n_ea_td: int, wafer_area_cm2: float = 78.5,
                          device_area_cm2: float = 4e-3, kr: float = 0.72) -> dict:
    """Estimate yield impact from detected EA-TDs."""
    ea_td_density = n_ea_td / wafer_area_cm2
    devices_on_wafer = int(wafer_area_cm2 / device_area_cm2)
    mean_ea_td_per_device = ea_td_density * device_area_cm2
    p_fail = 1 - (1 - kr) ** mean_ea_td_per_device
    yield_loss_pct = p_fail * 100
    return {"n_ea_td": n_ea_td, "ea_td_density_cm2": ea_td_density,
            "devices_on_wafer": devices_on_wafer, "yield_loss_pct": yield_loss_pct,
            "yield_pct": 100 - yield_loss_pct}
