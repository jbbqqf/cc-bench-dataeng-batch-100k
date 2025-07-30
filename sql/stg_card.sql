-- staging_card: conform raw_card for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    card_id,
trim(channel) as channel,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_card`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by card_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  card_id,
channel,
status,
duration_s,
  updated_at
from deduped
