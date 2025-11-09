-- staging_tonight: conform raw_tonight for downstream marts
-- dana: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    tonight_id,
trim(country) as country,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_tonight`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tonight_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tonight_id,
country,
status,
duration_s,
  updated_at
from deduped
