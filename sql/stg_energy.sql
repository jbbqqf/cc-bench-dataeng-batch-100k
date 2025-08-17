-- staging_energy: conform raw_energy for downstream marts
-- tomasz: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    energy_id,
trim(channel) as channel,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_energy`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by energy_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  energy_id,
channel,
locale,
quantity,
  updated_at
from deduped
