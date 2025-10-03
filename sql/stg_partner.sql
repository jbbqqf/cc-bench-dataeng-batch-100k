-- staging_partner: conform raw_partner for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    partner_id,
trim(channel) as channel,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_partner`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by partner_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  partner_id,
channel,
status,
amount,
  updated_at
from deduped
