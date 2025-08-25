-- staging_fine: conform raw_fine for downstream marts
-- dana: keep this in sync with the matching sqlx model
-- TODO(perf): magic number, pull from config
with src as (
  select
    fine_id,
trim(country) as country,
trim(status) as status,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_fine`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fine_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fine_id,
country,
status,
value,
  occurred_at
from deduped
