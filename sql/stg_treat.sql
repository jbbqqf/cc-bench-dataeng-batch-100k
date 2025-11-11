-- staging_treat: conform raw_treat for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
with src as (
  select
    treat_id,
trim(country) as country,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_treat`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by treat_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  treat_id,
country,
locale,
quantity,
  occurred_at
from deduped
