// Shared constants + tiny helpers for the Orbit Dataform models.
// Keep this dependency-free so it can be required from any .sqlx config block.

// Statuses we treat as "the order is done, no further state changes expected".
// Mirrors orbit.transforms.orders._TERMINAL on the python side -- keep in sync.
const TERMINAL_ORDER_STATUSES = ["delivered", "cancelled", "refunded"];

// Default partition expiration for the big fact tables (days). Finance only ever
// queries the trailing ~2y, anything older lives in the lake.
const FACT_PARTITION_EXPIRY_DAYS = 800;

// Tags so `dataform run --tags daily` only picks up the daily-refresh models.
const TAGS = {
  daily: "daily",
  staging: "staging",
  marts: "marts",
  hourly: "hourly",
};

function moneyRound(expr) {
  // BQ NUMERIC is exact; we still round to cents at the mart boundary so BI
  // tools don't surface 4-dp noise.
  return `round(${expr}, 2)`;
}

module.exports = {
  TERMINAL_ORDER_STATUSES,
  FACT_PARTITION_EXPIRY_DAYS,
  TAGS,
  moneyRound,
};
