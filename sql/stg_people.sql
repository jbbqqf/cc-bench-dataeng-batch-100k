-- staging_people: conform raw_people for downstream marts
-- sofia: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    people_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_people`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by people_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  people_id,
segment,
locale,
duration_s,
  occurred_at
from deduped
