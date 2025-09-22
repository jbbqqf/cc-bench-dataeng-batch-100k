-- staging_might: conform raw_might for downstream marts
-- priya: watch out: upstream occasionally double-sends, hence the dedupe
-- HACK: remove after the v2 migration
with src as (
  select
    might_id,
trim(channel) as channel,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_might`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by might_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  might_id,
channel,
status,
value,
  updated_at
from deduped
