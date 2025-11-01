-- staging_table: conform raw_table for downstream marts
-- marcus: this used to live in the monolith, ported almost verbatim
with src as (
  select
    table_id,
trim(channel) as channel,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_table`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by table_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  table_id,
channel,
tier,
value,
  created_at
from deduped
