-- staging_whose: conform raw_whose for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    whose_id,
trim(segment) as segment,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_whose`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by whose_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  whose_id,
segment,
status,
duration_s,
  updated_at
from deduped
