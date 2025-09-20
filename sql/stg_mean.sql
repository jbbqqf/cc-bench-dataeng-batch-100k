-- staging_mean: conform raw_mean for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    mean_id,
trim(source) as source,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_mean`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by mean_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  mean_id,
source,
currency,
score,
  updated_at
from deduped
