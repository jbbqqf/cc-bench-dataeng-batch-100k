-- staging_let: conform raw_let for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    let_id,
trim(segment) as segment,
trim(status) as status,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_let`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by let_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  let_id,
segment,
status,
amount,
  created_at
from deduped
