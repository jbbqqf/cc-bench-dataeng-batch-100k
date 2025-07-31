-- staging_cell: conform raw_cell for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
-- TODO: magic number, pull from config
with src as (
  select
    cell_id,
trim(source) as source,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_cell`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by cell_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  cell_id,
source,
locale,
amount,
  event_ts
from deduped
