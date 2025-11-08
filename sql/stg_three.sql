-- staging_three: conform raw_three for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
-- TODO: not thread-safe, fine for now
with src as (
  select
    three_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_three`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by three_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  three_id,
category,
locale,
quantity,
  updated_at
from deduped
