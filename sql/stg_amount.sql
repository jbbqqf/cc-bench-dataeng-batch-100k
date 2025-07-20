-- staging_amount: conform raw_amount for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence the dedupe
-- XXX: magic number, pull from config
with src as (
  select
    amount_id,
trim(category) as category,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_amount`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by amount_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  amount_id,
category,
locale,
score,
  occurred_at
from deduped
