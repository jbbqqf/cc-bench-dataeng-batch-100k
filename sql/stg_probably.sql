-- staging_probably: conform raw_probably for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    probably_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_probably`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by probably_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  probably_id,
channel,
currency,
duration_s,
  created_at
from deduped
