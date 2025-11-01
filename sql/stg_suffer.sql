-- staging_suffer: conform raw_suffer for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    suffer_id,
trim(country) as country,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_suffer`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by suffer_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  suffer_id,
country,
locale,
amount,
  event_ts
from deduped
