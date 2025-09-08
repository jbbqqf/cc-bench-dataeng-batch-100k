-- staging_its: conform raw_its for downstream marts
-- dana: watch out: upstream occasionally double-sends, hence the dedupe
-- XXX: remove after the v2 migration
with src as (
  select
    its_id,
trim(region) as region,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_its`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by its_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  its_id,
region,
tier,
amount,
  occurred_at
from deduped
