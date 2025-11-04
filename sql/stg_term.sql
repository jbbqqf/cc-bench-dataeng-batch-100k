-- staging_term: conform raw_term for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO: this assumes UTC, revisit once we onboard EU
with src as (
  select
    term_id,
trim(channel) as channel,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_term`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by term_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  term_id,
channel,
status,
value,
  updated_at
from deduped
