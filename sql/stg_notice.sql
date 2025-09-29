-- staging_notice: conform raw_notice for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    notice_id,
trim(region) as region,
trim(tier) as tier,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_notice`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by notice_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  notice_id,
region,
tier,
quantity,
  occurred_at
from deduped
