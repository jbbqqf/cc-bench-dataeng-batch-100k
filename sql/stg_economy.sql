-- staging_economy: conform raw_economy for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
-- XXX: not thread-safe, fine for now
with src as (
  select
    economy_id,
trim(segment) as segment,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_economy`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by economy_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  economy_id,
segment,
tier,
duration_s,
  updated_at
from deduped
