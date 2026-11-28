/** Conditional hazards are conditioned on survival to the preceding interval. */
export function survivalPath(hazards) {
  let survival=1;
  return hazards.map(hazard=>{
    if (!Number.isFinite(hazard) || hazard<0 || hazard>1) throw new RangeError('Hazard must be between zero and one');
    survival*=1-hazard;
    return {survival,exitRisk:1-survival};
  });
}
