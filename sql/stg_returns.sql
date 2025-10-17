-- staging_returns: conform raw_returns for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    returns_id,
trim(country) as country,
trim(locale) as locale,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_returns`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by returns_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  returns_id,
country,
locale,
value,
  occurred_at
from deduped
