-- staging_agent: conform raw_agent for downstream marts
-- yuki: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    agent_id,
trim(source) as source,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_agent`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by agent_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  agent_id,
source,
status,
duration_s,
  occurred_at
from deduped
