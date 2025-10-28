-- staging_star: conform raw_star for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
with src as (
  select
    star_id,
trim(channel) as channel,
trim(tier) as tier,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_star`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by star_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  star_id,
channel,
tier,
value,
  updated_at
from deduped
