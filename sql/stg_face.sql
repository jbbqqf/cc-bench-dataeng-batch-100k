-- staging_face: conform raw_face for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    face_id,
trim(region) as region,
trim(locale) as locale,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_face`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by face_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  face_id,
region,
locale,
value,
  updated_at
from deduped
