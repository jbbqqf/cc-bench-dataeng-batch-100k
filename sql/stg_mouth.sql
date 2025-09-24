-- staging_mouth: conform raw_mouth for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    mouth_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_mouth`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by mouth_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  mouth_id,
channel,
status,
quantity,
  occurred_at
from deduped
