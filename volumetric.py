"""International parcel volumetric weight and box-removal savings calculator."""

from typing import Dict, Tuple


def calculate_volumetric_weight(
    actual_weight_kg: float,
    dims_cm: Tuple[float, float, float],
    divisor: int = 6000,
) -> Dict[str, object]:
    length, width, height = dims_cm
    volumetric_kg = round((length * width * height) / divisor, 2)
    billable_kg = round(max(actual_weight_kg, volumetric_kg), 2)
    return {
        "actual_weight_kg": actual_weight_kg,
        "volumetric_kg": volumetric_kg,
        "billable_kg": billable_kg,
        "billed_by": "volumetric" if volumetric_kg > actual_weight_kg else "actual",
        "divisor": divisor,
    }


def estimate_repacking_savings(
    actual_weight_kg: float,
    original_dims_cm: Tuple[float, float, float],
    repacked_dims_cm: Tuple[float, float, float],
    divisor: int = 6000,
    rate_per_kg_usd: float = 11.5,
) -> Dict[str, float]:
    before = calculate_volumetric_weight(actual_weight_kg, original_dims_cm, divisor)
    after = calculate_volumetric_weight(actual_weight_kg, repacked_dims_cm, divisor)
    weight_saved_kg = round(max(0.0, before["billable_kg"] - after["billable_kg"]), 2)
    savings_pct = round((weight_saved_kg / before["billable_kg"]) * 100, 1) if before["billable_kg"] > 0 else 0.0
    return {
        "original_billable_kg": before["billable_kg"],
        "repacked_billable_kg": after["billable_kg"],
        "weight_saved_kg": weight_saved_kg,
        "savings_percent": savings_pct,
        "estimated_savings_usd": round(weight_saved_kg * rate_per_kg_usd, 2),
    }


if __name__ == "__main__":
    print(
        estimate_repacking_savings(
            actual_weight_kg=2.1,
            original_dims_cm=(38, 30, 26),
            repacked_dims_cm=(30, 24, 17),
            divisor=6000,
            rate_per_kg_usd=11.5,
        )
    )
