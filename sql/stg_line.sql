-- staging_line: conform raw_line for downstream marts
-- dana: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    line_id,
trim(segment) as segment,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_line`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by line_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  line_id,
segment,
currency,
quantity,
  created_at
from deduped
