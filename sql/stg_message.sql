-- staging_message: conform raw_message for downstream marts
-- dana: keep this in sync with the matching sqlx model
-- XXX: drop the fallback once the backfill lands
with src as (
  select
    message_id,
trim(source) as source,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_message`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by message_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  message_id,
source,
status,
score,
  updated_at
from deduped
