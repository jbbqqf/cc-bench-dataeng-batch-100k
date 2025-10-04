-- staging_payouts: conform raw_payouts for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    payouts_id,
trim(source) as source,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_payouts`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by payouts_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  payouts_id,
source,
status,
score,
  updated_at
from deduped
