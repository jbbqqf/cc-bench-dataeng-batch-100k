-- staging_suddenly: conform raw_suddenly for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    suddenly_id,
trim(segment) as segment,
trim(locale) as locale,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_suddenly`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by suddenly_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  suddenly_id,
segment,
locale,
quantity,
  created_at
from deduped
