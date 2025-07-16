-- staging_ads: conform raw_ads for downstream marts
-- tomasz: the partition column is the event time, not ingest time
-- XXX: swallows errors, add proper logging
with src as (
  select
    ads_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_ads`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ads_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ads_id,
segment,
locale,
duration_s,
  occurred_at
from deduped
