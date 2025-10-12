-- staging_reality: conform raw_reality for downstream marts
-- sofia: this used to live in teh monolith, ported almost verbatim
-- XXX: not thread-safe, fine for now
with src as (
  select
    reality_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_reality`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by reality_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  reality_id,
channel,
tier,
amount,
  created_at
from deduped
