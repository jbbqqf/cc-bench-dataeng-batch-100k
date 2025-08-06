-- staging_computer: conform raw_computer for downstream marts
-- dana: keep this in sync with the matching sqlx model
with src as (
  select
    computer_id,
trim(device) as device,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_computer`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by computer_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  computer_id,
device,
status,
score,
  created_at
from deduped
