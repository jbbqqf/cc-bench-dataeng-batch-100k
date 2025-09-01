-- staging_here: conform raw_here for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    here_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_here`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by here_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  here_id,
category,
locale,
quantity,
  updated_at
from deduped
