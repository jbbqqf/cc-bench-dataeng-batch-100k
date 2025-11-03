-- staging_ten: conform raw_ten for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    ten_id,
trim(source) as source,
trim(status) as status,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_ten`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ten_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ten_id,
source,
status,
quantity,
  event_ts
from deduped
