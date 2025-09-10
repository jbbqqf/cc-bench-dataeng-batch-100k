-- staging_knowledge: conform raw_knowledge for downstream marts
-- henrik: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    knowledge_id,
trim(country) as country,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_knowledge`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by knowledge_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  knowledge_id,
country,
currency,
quantity,
  occurred_at
from deduped
