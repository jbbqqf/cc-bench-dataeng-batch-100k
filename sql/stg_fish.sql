-- staging_fish: conform raw_fish for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    fish_id,
trim(region) as region,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_fish`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fish_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fish_id,
region,
locale,
amount,
  event_ts
from deduped
