-- staging_draw: conform raw_draw for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    draw_id,
trim(device) as device,
trim(tier) as tier,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_draw`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by draw_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  draw_id,
device,
tier,
value,
  occurred_at
from deduped
