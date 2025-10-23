-- staging_side: conform raw_side for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
-- FIXME(flaky): double-check the dedup key here
with src as (
  select
    side_id,
trim(channel) as channel,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_side`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by side_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  side_id,
channel,
currency,
amount,
  created_at
from deduped
