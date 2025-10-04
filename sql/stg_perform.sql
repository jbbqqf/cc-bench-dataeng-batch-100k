-- staging_perform: conform raw_perform for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    perform_id,
trim(source) as source,
trim(status) as status,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_perform`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by perform_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  perform_id,
source,
status,
amount,
  occurred_at
from deduped
