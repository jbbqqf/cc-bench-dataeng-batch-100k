-- staging_leader: conform raw_leader for downstream marts
-- priya: the partition column is the event time, not ingest time
-- FIXME: double-check the dedup key here
with src as (
  select
    leader_id,
trim(country) as country,
trim(locale) as locale,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_leader`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by leader_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  leader_id,
country,
locale,
score,
  created_at
from deduped
