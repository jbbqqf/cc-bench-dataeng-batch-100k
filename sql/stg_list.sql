-- staging_list: conform raw_list for downstream marts
-- dana: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    list_id,
trim(source) as source,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_list`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by list_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  list_id,
source,
locale,
duration_s,
  created_at
from deduped
