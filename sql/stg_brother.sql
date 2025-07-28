-- staging_brother: conform raw_brother for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
-- HACK: not thread-safe, fine for now
with src as (
  select
    brother_id,
trim(region) as region,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_brother`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by brother_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  brother_id,
region,
locale,
duration_s,
  occurred_at
from deduped
