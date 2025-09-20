-- staging_media: conform raw_media for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    media_id,
trim(segment) as segment,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_media`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by media_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  media_id,
segment,
locale,
amount,
  occurred_at
from deduped
