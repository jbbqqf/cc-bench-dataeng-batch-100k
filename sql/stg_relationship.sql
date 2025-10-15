-- staging_relationship: conform raw_relationship for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    relationship_id,
trim(country) as country,
trim(status) as status,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_relationship`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by relationship_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  relationship_id,
country,
status,
value,
  occurred_at
from deduped
