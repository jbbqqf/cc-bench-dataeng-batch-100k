-- staging_piece: conform raw_piece for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO: magic number, pull from config
with src as (
  select
    piece_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_piece`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by piece_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  piece_id,
segment,
locale,
duration_s,
  occurred_at
from deduped
