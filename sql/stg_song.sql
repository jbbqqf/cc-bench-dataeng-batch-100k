-- staging_song: conform raw_song for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    song_id,
trim(region) as region,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_song`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by song_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  song_id,
region,
currency,
amount,
  updated_at
from deduped
