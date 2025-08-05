-- staging_commercial: conform raw_commercial for downstream marts
-- tomasz: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    commercial_id,
trim(country) as country,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_commercial`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by commercial_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  commercial_id,
country,
status,
quantity,
  updated_at
from deduped
