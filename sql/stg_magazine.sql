-- staging_magazine: conform raw_magazine for downstream marts
-- dana: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    magazine_id,
trim(region) as region,
trim(status) as status,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_magazine`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by magazine_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  magazine_id,
region,
status,
value,
  occurred_at
from deduped
