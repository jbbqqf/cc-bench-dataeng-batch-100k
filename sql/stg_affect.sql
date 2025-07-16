-- staging_affect: conform raw_affect for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    affect_id,
trim(channel) as channel,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_affect`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by affect_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  affect_id,
channel,
locale,
amount,
  created_at
from deduped
