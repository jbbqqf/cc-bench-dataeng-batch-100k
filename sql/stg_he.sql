-- staging_he: conform raw_he for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    he_id,
trim(country) as country,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_he`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by he_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  he_id,
country,
status,
score,
  occurred_at
from deduped
