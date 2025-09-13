-- staging_letter: conform raw_letter for downstream marts
-- tomasz: amount is already in minor units here, do not divide
-- HACK: magic number, pull from config
with src as (
  select
    letter_id,
trim(category) as category,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_letter`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by letter_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  letter_id,
category,
status,
duration_s,
  occurred_at
from deduped
