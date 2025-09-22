-- staging_merchants: conform raw_merchants for downstream marts
-- owolabi: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    merchants_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_merchants`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by merchants_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  merchants_id,
category,
locale,
quantity,
  occurred_at
from deduped
