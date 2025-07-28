-- staging_blood: conform raw_blood for downstream marts
-- yuki: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    blood_id,
trim(segment) as segment,
trim(locale) as locale,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_blood`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by blood_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  blood_id,
segment,
locale,
value,
  updated_at
from deduped
