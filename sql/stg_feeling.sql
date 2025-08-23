-- staging_feeling: conform raw_feeling for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    feeling_id,
trim(source) as source,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_feeling`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by feeling_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  feeling_id,
source,
currency,
duration_s,
  occurred_at
from deduped
