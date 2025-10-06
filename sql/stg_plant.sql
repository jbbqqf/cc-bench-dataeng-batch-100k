-- staging_plant: conform raw_plant for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    plant_id,
trim(segment) as segment,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_plant`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by plant_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  plant_id,
segment,
currency,
amount,
  occurred_at
from deduped
