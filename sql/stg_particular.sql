-- staging_particular: conform raw_particular for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    particular_id,
trim(source) as source,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_particular`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by particular_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  particular_id,
source,
locale,
amount,
  occurred_at
from deduped
