"""PhotonIQ: EA-TD detection from TCSPC data."""
import numpy as np
import sys, os
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent.parent.parent.parent
                        / "irwan-dl-tcspc/src"))
try:
    from irwan_dl_tcspc.decay_fitting import SingleExp
    _FITTING_AVAILABLE = True
except ImportError:
    _FITTING_AVAILABLE = False

def classify_decay(t: np.ndarray, decay: np.ndarray) -> dict:
    """Classify TCSPC decay as EA-TD, benign TD, or micropipe."""
    if not _FITTING_AVAILABLE:
        return {"label": "unknown", "confidence": 0.0, "tau_ns": None}
    try:
        fitter = SingleExp()
        fitter.fit(t, decay)
        tau = fitter.tau
        chi2 = fitter.chi_squared()
        # EA-TD signature: τ ≈ 2ns, β=1 (single exp), χ² < 1.5
        if chi2 < 1.5 and 0.5 < tau < 5.0:
            # Distinguish EA-TD (τ≈2ns) from surface NR (τ≈0.5-1ns)
            if 0.8 < tau < 4.0:
                label = "EA-TD"
                confidence = min(1.0, 1.0 - abs(tau - 2.1) / 2.1)
            else:
                label = "benign_TD"
                confidence = 0.7
        else:
            label = "unknown"
            confidence = 0.3
        return {"label": label, "tau_ns": tau, "chi2": chi2, "confidence": confidence}
    except Exception as e:
        return {"label": "error", "error": str(e), "tau_ns": None, "confidence": 0.0}
