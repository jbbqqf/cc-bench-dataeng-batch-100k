-- staging_skin: conform raw_skin for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    skin_id,
trim(source) as source,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_skin`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by skin_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  skin_id,
source,
status,
score,
  updated_at
from deduped
