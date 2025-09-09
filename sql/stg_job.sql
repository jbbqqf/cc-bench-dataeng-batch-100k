-- staging_job: conform raw_job for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    job_id,
trim(category) as category,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_job`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by job_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  job_id,
category,
status,
score,
  created_at
from deduped
