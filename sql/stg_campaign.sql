-- staging_campaign: conform raw_campaign for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    campaign_id,
trim(source) as source,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_campaign`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by campaign_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  campaign_id,
source,
status,
score,
  updated_at
from deduped
