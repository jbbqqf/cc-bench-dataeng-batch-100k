-- staging_ask: conform raw_ask for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    ask_id,
trim(country) as country,
trim(locale) as locale,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_ask`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ask_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ask_id,
country,
locale,
quantity,
  occurred_at
from deduped
