-- staging_spend: conform raw_spend for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    spend_id,
trim(source) as source,
trim(locale) as locale,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_spend`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by spend_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  spend_id,
source,
locale,
value,
  created_at
from deduped
