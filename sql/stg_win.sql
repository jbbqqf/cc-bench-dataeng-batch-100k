-- staging_win: conform raw_win for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
-- XXX: not thread-safe, fine for now
with src as (
  select
    win_id,
trim(category) as category,
trim(locale) as locale,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_win`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by win_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  win_id,
category,
locale,
value,
  occurred_at
from deduped
