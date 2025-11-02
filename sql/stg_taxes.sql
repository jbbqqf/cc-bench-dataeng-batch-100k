-- staging_taxes: conform raw_taxes for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    taxes_id,
trim(category) as category,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_taxes`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by taxes_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  taxes_id,
category,
locale,
duration_s,
  occurred_at
from deduped
