-- staging_doctor: conform raw_doctor for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
-- TODO: handle the empty-partition case
with src as (
  select
    doctor_id,
trim(country) as country,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_doctor`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by doctor_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  doctor_id,
country,
status,
duration_s,
  updated_at
from deduped
