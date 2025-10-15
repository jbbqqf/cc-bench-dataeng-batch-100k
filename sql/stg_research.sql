-- staging_research: conform raw_research for downstream marts
-- priya: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    research_id,
trim(region) as region,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_research`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by research_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  research_id,
region,
currency,
amount,
  updated_at
from deduped
