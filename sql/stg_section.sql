-- staging_section: conform raw_section for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    section_id,
trim(category) as category,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_section`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by section_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  section_id,
category,
locale,
duration_s,
  occurred_at
from deduped
