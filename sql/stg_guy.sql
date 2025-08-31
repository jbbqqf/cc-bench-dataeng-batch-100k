-- staging_guy: conform raw_guy for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    guy_id,
trim(segment) as segment,
trim(currency) as currency,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_guy`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by guy_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  guy_id,
segment,
currency,
value,
  created_at
from deduped
