-- staging_agree: conform raw_agree for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
-- FIXME: remove after the v2 migration
with src as (
  select
    agree_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_agree`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by agree_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  agree_id,
channel,
status,
quantity,
  occurred_at
from deduped
