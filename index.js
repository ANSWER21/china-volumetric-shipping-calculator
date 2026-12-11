/**
 * Calculate volumetric and billable weight for international air parcels.
 * @param {number} actualWeightKg
 * @param {[number, number, number]} dimsCm - [length, width, height] in cm
 * @param {number} [divisor=6000] - 5000 (DHL/FedEx/UPS), 6000 (special lines), 8000 (economy)
 */
export function calculateVolumetricWeight(actualWeightKg, dimsCm, divisor = 6000) {
  const [l, w, h] = dimsCm
  const volumetricKg = Number(((l * w * h) / divisor).toFixed(2))
  const billableKg = Number(Math.max(actualWeightKg, volumetricKg).toFixed(2))
  return {
    actualWeightKg,
    volumetricKg,
    billableKg,
    billedBy: volumetricKg > actualWeightKg ? 'volumetric' : 'actual',
    divisor
  }
}

/**
 * Estimate international shipping savings after removing bulky domestic cartons.
 */
export function estimateRepackingSavings({
  actualWeightKg,
  originalDimsCm,
  repackedDimsCm,
  divisor = 6000,
  ratePerKgUsd = 11.5
}) {
  const before = calculateVolumetricWeight(actualWeightKg, originalDimsCm, divisor)
  const after = calculateVolumetricWeight(actualWeightKg, repackedDimsCm, divisor)
  const weightSavedKg = Number(Math.max(0, before.billableKg - after.billableKg).toFixed(2))
  const savingsPercent = before.billableKg > 0
    ? Number(((weightSavedKg / before.billableKg) * 100).toFixed(1))
    : 0
  const estimatedSavingsUsd = Number((weightSavedKg * ratePerKgUsd).toFixed(2))

  return {
    originalBillableKg: before.billableKg,
    repackedBillableKg: after.billableKg,
    weightSavedKg,
    savingsPercent,
    estimatedSavingsUsd
  }
}
