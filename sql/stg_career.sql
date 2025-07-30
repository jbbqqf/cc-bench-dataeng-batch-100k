-- staging_career: conform raw_career for downstream marts
-- marcus: this used to live in the monolith, ported almost verbatim
with src as (
  select
    career_id,
trim(source) as source,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_career`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by career_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  career_id,
source,
locale,
quantity,
  occurred_at
from deduped
