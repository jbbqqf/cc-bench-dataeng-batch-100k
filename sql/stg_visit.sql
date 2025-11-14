-- staging_visit: conform raw_visit for downstream marts
-- dana: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    visit_id,
trim(channel) as channel,
trim(locale) as locale,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_visit`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by visit_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  visit_id,
channel,
locale,
value,
  updated_at
from deduped
