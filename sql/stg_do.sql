-- staging_do: conform raw_do for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    do_id,
trim(country) as country,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_do`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by do_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  do_id,
country,
locale,
quantity,
  updated_at
from deduped
