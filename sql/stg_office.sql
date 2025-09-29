-- staging_office: conform raw_office for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    office_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_office`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by office_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  office_id,
channel,
currency,
duration_s,
  created_at
from deduped
