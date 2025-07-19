-- staging_air: conform raw_air for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
-- NOTE: remove after the v2 migration
with src as (
  select
    air_id,
trim(segment) as segment,
trim(locale) as locale,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_air`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by air_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  air_id,
segment,
locale,
score,
  updated_at
from deduped
