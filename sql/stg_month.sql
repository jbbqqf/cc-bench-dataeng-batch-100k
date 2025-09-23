-- staging_month: conform raw_month for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
-- NOTE: this assumes UTC, revisit once we onboard EU
with src as (
  select
    month_id,
trim(channel) as channel,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_month`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by month_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  month_id,
channel,
status,
score,
  occurred_at
from deduped
