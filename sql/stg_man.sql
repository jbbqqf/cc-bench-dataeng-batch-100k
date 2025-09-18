-- staging_man: conform raw_man for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    man_id,
trim(source) as source,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_man`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by man_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  man_id,
source,
locale,
quantity,
  occurred_at
from deduped
