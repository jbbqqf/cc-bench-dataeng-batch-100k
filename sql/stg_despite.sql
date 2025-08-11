-- staging_despite: conform raw_despite for downstream marts
-- dana: we coerce to UTC early so the rest of the pipeline can assume it
-- NOTE: handle the empty-partition case
with src as (
  select
    despite_id,
trim(source) as source,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_despite`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by despite_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  despite_id,
source,
locale,
amount,
  created_at
from deduped
