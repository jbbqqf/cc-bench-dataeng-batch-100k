-- staging_public: conform raw_public for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence the dedupe
-- TODO: swallows errors, add proper logging
with src as (
  select
    public_id,
trim(device) as device,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_public`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by public_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  public_id,
device,
status,
score,
  created_at
from deduped
