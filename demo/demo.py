#!/usr/bin/env python3
"""
PhotonIQ End-to-End Demo
Detect → Classify → Yield Impact
"""
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))

from photoniq.detect import classify_decay
from photoniq.kill_ratio import estimate_yield_impact

def main():
    print("=" * 60)
    print("  PhotonIQ — AI-Powered SiC Wafer Defect Detection")
    print("  Detect. Classify. Optimize.")
    print("=" * 60)

    np.random.seed(42)
    t = np.linspace(0, 20, 1000)  # ns
    n_scan_points = 50  # simulated confocal scan positions

    print(f"\nScanning {n_scan_points} positions on 4H-SiC wafer...")
    print(f"Technique: confocal subsurface defect-PL spectromicroscopy")
    print(f"Excitation: λ = 375 nm (sub-bandgap), TCSPC: Becker & Hickl SPC-150\n")

    ea_td_count = 0
    classifications = []

    for i in range(n_scan_points):
        tau_true = np.random.choice([2.1, 0.7, 5.0], p=[0.08, 0.12, 0.80])
        is_ea_td = tau_true == 2.1
        A = np.random.uniform(500, 5000)
        decay = A * np.exp(-t/tau_true) + 5
        decay += np.random.poisson(np.maximum(decay, 0)) - decay

        result = classify_decay(t, decay)
        classifications.append(result)
        if result["label"] == "EA-TD":
            ea_td_count += 1
            print(f"  Position {i+1:2d}: ⚡ EA-TD detected! τ={result['tau_ns']:.2f}ns, χ²={result.get('chi2',0):.3f}")

    # Summary
    yield_data = estimate_yield_impact(ea_td_count)
    print(f"\n{'='*60}")
    print(f"RESULTS:")
    print(f"  Scan positions: {n_scan_points}")
    print(f"  EA-TDs detected: {ea_td_count} ({ea_td_count/n_scan_points*100:.1f}%)")
    print(f"  EA-TD density: {yield_data['ea_td_density_cm2']:.1f} cm⁻²")
    print(f"  Estimated yield loss: {yield_data['yield_loss_pct']:.1f}%")
    print(f"  Estimated yield: {yield_data['yield_pct']:.1f}%")

    # Sustainability impact
    embodied_carbon = 180  # kg CO₂ per 6-inch SiC wafer
    wafers_per_year = 10000  # industry scale
    pct_defective_without = 15  # without screening
    pct_defective_with = yield_data['yield_loss_pct']
    wafers_saved = wafers_per_year * (pct_defective_without - pct_defective_with) / 100
    co2_saved = wafers_saved * embodied_carbon / 1000  # tonnes
    print(f"\n🌍 SUSTAINABILITY IMPACT (industry scale):")
    print(f"  Wafers saved from landfill: {int(wafers_saved)}/year")
    print(f"  CO₂ emissions avoided: {co2_saved:.0f} tonnes/year")
    print(f"  ≡ {int(co2_saved/2.3):,} transatlantic flights avoided")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
