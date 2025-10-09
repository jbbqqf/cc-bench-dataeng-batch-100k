-- staging_project: conform raw_project for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    project_id,
trim(region) as region,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_project`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by project_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  project_id,
region,
currency,
score,
  updated_at
from deduped
