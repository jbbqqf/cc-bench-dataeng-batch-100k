-- staging_theory: conform raw_theory for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    theory_id,
trim(channel) as channel,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_theory`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by theory_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  theory_id,
channel,
locale,
score,
  occurred_at
from deduped
