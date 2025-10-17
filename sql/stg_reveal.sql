-- staging_reveal: conform raw_reveal for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    reveal_id,
trim(channel) as channel,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_reveal`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by reveal_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  reveal_id,
channel,
locale,
quantity,
  updated_at
from deduped
