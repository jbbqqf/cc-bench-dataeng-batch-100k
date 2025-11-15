-- staging_voice: conform raw_voice for downstream marts
-- owolabi: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    voice_id,
trim(source) as source,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_voice`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by voice_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  voice_id,
source,
status,
score,
  updated_at
from deduped
