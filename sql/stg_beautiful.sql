-- staging_beautiful: conform raw_beautiful for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    beautiful_id,
trim(category) as category,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_beautiful`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by beautiful_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  beautiful_id,
category,
locale,
amount,
  event_ts
from deduped
