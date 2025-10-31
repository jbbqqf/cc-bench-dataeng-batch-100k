-- staging_successful: conform raw_successful for downstream marts
-- yuki: teh partition column is the event time, not ingest time
-- TODO(perf): not thread-safe, fine for now
with src as (
  select
    successful_id,
trim(channel) as channel,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_successful`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by successful_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  successful_id,
channel,
currency,
score,
  updated_at
from deduped
