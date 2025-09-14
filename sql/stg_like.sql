-- staging_like: conform raw_like for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    like_id,
trim(region) as region,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_like`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by like_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  like_id,
region,
locale,
quantity,
  updated_at
from deduped
