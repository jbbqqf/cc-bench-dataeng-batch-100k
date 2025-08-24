-- staging_film: conform raw_film for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    film_id,
trim(source) as source,
trim(status) as status,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_film`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by film_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  film_id,
source,
status,
amount,
  occurred_at
from deduped
