-- staging_choose: conform raw_choose for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    choose_id,
trim(country) as country,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_choose`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by choose_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  choose_id,
country,
status,
amount,
  updated_at
from deduped
