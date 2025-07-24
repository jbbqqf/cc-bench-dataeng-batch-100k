-- staging_ball: conform raw_ball for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    ball_id,
trim(region) as region,
trim(tier) as tier,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_ball`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ball_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ball_id,
region,
tier,
quantity,
  updated_at
from deduped
