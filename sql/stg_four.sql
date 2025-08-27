-- staging_four: conform raw_four for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    four_id,
trim(device) as device,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_four`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by four_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  four_id,
device,
status,
duration_s,
  updated_at
from deduped
