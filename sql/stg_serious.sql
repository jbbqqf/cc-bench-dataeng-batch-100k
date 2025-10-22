-- staging_serious: conform raw_serious for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    serious_id,
trim(segment) as segment,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_serious`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by serious_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  serious_id,
segment,
tier,
score,
  updated_at
from deduped
