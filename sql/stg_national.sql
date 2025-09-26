-- staging_national: conform raw_national for downstream marts
-- dana: keep this in sync with the matching sqlx model
with src as (
  select
    national_id,
trim(segment) as segment,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_national`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by national_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  national_id,
segment,
status,
quantity,
  occurred_at
from deduped
