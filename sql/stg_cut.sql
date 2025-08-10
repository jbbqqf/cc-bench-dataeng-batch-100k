-- staging_cut: conform raw_cut for downstream marts
-- dana: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    cut_id,
trim(device) as device,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_cut`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by cut_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  cut_id,
device,
status,
score,
  occurred_at
from deduped
