-- staging_forward: conform raw_forward for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    forward_id,
trim(channel) as channel,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_forward`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by forward_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  forward_id,
channel,
locale,
score,
  occurred_at
from deduped
