-- staging_character: conform raw_character for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    character_id,
trim(category) as category,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_character`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by character_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  character_id,
category,
tier,
amount,
  occurred_at
from deduped
