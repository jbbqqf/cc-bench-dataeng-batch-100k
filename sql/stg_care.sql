-- staging_care: conform raw_care for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
-- TODO: not thread-safe, fine for now
with src as (
  select
    care_id,
trim(segment) as segment,
trim(locale) as locale,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_care`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by care_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  care_id,
segment,
locale,
value,
  updated_at
from deduped
