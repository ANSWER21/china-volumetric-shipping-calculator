# China Volumetric Weight & Parcel Consolidation Calculator (JS & Python)

Lightweight, zero-dependency JavaScript and Python utilities for calculating **international air courier volumetric (dimensional) weight**, **chargeable weight**, and **box-removal repacking savings** when shipping parcels from China (1688, Taobao, Xianyu) to the US, EU, UK, and AU.

Maintained by **[TroveCN](https://trovecn.com)** — transparent China sourcing, free HD warehouse QC photos, 180-day free storage, and parcel consolidation.

---

## Why Volumetric Weight Matters

International air carriers bill by whichever is greater: **actual scale weight** or **volumetric weight**:

```text
Volumetric Weight (kg) = (Length_cm × Width_cm × Height_cm) / Divisor
Billable Weight (kg)   = max(Actual_Weight_kg, Volumetric_Weight_kg)
```

Common carrier divisors:
- **`5000`**: Express air couriers (DHL, FedEx, UPS)
- **`6000`**: Dedicated tax-free / economy special lines (US/EU/UK/AU)
- **`8000`**: Select light-goods economy lines

Removing bulky Chinese domestic shipping cartons and retail air gaps typically reduces billable weight by **25% to 45%**.

---

## Included Files

- [`index.js`](index.js) — Zero-dependency ES module (`calculateVolumetricWeight`, `estimateRepackingSavings`)
- [`volumetric.py`](volumetric.py) — Python 3 module with CLI example
- [`1688-repacking-benchmarks.csv`](1688-repacking-benchmarks.csv) — Real-world before/after box-removal consolidation benchmarks (craft supplies, custom keyboards, low-MOQ Etsy packaging)

---

## Quick Usage

### JavaScript (ESM)

```js
import { estimateRepackingSavings } from './index.js'

const result = estimateRepackingSavings({
  actualWeightKg: 2.1,
  originalDimsCm: [38, 30, 26], // original domestic China boxes
  repackedDimsCm: [30, 24, 17], // after box removal & consolidation
  divisor: 6000,
  ratePerKgUsd: 11.5
})

console.log(result)
// {
//   originalBillableKg: 4.94,
//   repackedBillableKg: 2.1,
//   weightSavedKg: 2.84,
//   savingsPercent: 57.5,
//   estimatedSavingsUsd: 32.66
// }
```

### Python

```python
from volumetric import estimate_repacking_savings

print(estimate_repacking_savings(
    actual_weight_kg=2.1,
    original_dims_cm=(38, 30, 26),
    repacked_dims_cm=(30, 24, 17),
    divisor=6000,
    rate_per_kg_usd=11.5,
))
```

---

## Interactive Web Tools & Guides

Prefer an interactive calculator or sourcing guides?
- **[Free Online Volumetric Weight & Box-Removal Calculator](https://trovecn.com/shipping-estimate)**
- **[Real China Warehouse HD QC Photo Gallery](https://trovecn.com/qc-gallery)**
- **[Low-MOQ 1688 Packaging Finds for Small Businesses](https://trovecn.com/china-finds/small-business-packaging)**
- **[Superbuy / Sugargoo Alternative Comparison (2026)](https://trovecn.com/guide/superbuy-alternative-small-business)**

---

## License

MIT License
