-- staging_system: conform raw_system for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    system_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_system`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by system_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  system_id,
category,
locale,
quantity,
  occurred_at
from deduped
