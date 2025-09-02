-- staging_his: conform raw_his for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
with src as (
  select
    his_id,
trim(country) as country,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_his`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by his_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  his_id,
country,
locale,
duration_s,
  occurred_at
from deduped
