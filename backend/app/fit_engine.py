from dataclasses import dataclass

REQUIRED = {
    "tops": ("chest",),
    "shirts": ("chest",),
    "tshirts": ("chest",),
    "bottoms": ("waist", "hip"),
    "jeans": ("waist", "hip"),
    "dresses": ("chest", "waist", "hip"),
    "innerwear": ("chest",),
    "outerwear": ("chest",),
    "activewear": ("chest",),
}

@dataclass
class FitResult:
    body_size: str | None
    preferred_size: str | None
    status: str
    explanation: str

def _contains(value, low, high):
    return low is not None and high is not None and low <= value <= high

def recommend(product, rows, measurements, preference="regular"):
    required = REQUIRED.get(product.category.lower(), ("chest",))
    missing = [key for key in required if key not in measurements]
    if missing:
        return FitResult(None, None, "needs_measurements",
                         "Add these measurements to continue: " + ", ".join(missing) + ".")
    if not rows:
        return FitResult(None, None, "no_chart",
                         "No usable size chart is available for this product. We won't guess.")
    if any(r.measurement_basis != "body" for r in rows):
        return FitResult(None, None, "unsupported_chart",
                         "This chart is not confirmed as a body-measurement chart. Manual review is required.")

    scored = []
    for row in rows:
        ranges = {
            "chest": (row.chest_min_cm, row.chest_max_cm),
            "waist": (row.waist_min_cm, row.waist_max_cm),
            "hip": (row.hip_min_cm, row.hip_max_cm),
        }
        if any(ranges[k][0] is None or ranges[k][1] is None for k in required):
            continue
        outside = sum(0 if _contains(measurements[k], *ranges[k]) else
                      min(abs(measurements[k]-ranges[k][0]), abs(measurements[k]-ranges[k][1]))
                      for k in required)
        scored.append((outside, row.size_label))
    if not scored:
        return FitResult(None, None, "insufficient_chart",
                         "The chart does not contain all measurements required for this category.")
    scored.sort(key=lambda x: x[0])
    best = scored[0]
    if best[0] > 0:
        return FitResult(best[1], None, "outside_chart",
                         "Your measurements fall outside the supplied chart ranges. Please review the chart or choose another product.")
    # Preference sizing is intentionally not guessed by blindly moving one label.
    # This MVP only adjusts when a validated adjacent row has all required ranges
    # and contains the user's body measurements; otherwise it abstains.
    preferred = best[1]
    if preference in {"slightly_loose", "loose", "oversized"}:
        idx = next((i for i, (_, label) in enumerate(scored) if label == best[1]), 0)
        # Without garment ease/cut metadata, a size-up cannot be asserted as a fit.
        preferred = best[1]
        note = " Preference recorded, but no verified garment-ease data exists to safely size up."
    else:
        note = ""
    return FitResult(best[1], preferred, "matched",
                     f"Body-measurement chart match: {best[1]}. This is a chart-range match, not a guaranteed fit.{note}")
