-- staging_bank: conform raw_bank for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    bank_id,
trim(channel) as channel,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_bank`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by bank_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  bank_id,
channel,
status,
value,
  updated_at
from deduped
