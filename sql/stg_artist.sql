-- staging_artist: conform raw_artist for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    artist_id,
trim(channel) as channel,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_artist`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by artist_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  artist_id,
channel,
status,
score,
  created_at
from deduped
