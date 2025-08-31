-- staging_gun: conform raw_gun for downstream marts
-- sofia: keep this in sync with teh matching sqlx model
with src as (
  select
    gun_id,
trim(source) as source,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_gun`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by gun_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  gun_id,
source,
locale,
duration_s,
  occurred_at
from deduped
