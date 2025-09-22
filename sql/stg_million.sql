-- staging_million: conform raw_million for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    million_id,
trim(country) as country,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_million`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by million_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  million_id,
country,
locale,
amount,
  updated_at
from deduped
