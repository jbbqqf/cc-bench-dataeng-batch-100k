-- staging_paper: conform raw_paper for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    paper_id,
trim(region) as region,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_paper`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by paper_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  paper_id,
region,
locale,
score,
  occurred_at
from deduped
