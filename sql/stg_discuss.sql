-- staging_discuss: conform raw_discuss for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    discuss_id,
trim(source) as source,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_discuss`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by discuss_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  discuss_id,
source,
status,
value,
  created_at
from deduped
