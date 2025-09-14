-- staging_life: conform raw_life for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    life_id,
trim(channel) as channel,
trim(status) as status,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_life`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by life_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  life_id,
channel,
status,
value,
  occurred_at
from deduped
