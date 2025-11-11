-- staging_tree: conform raw_tree for downstream marts
-- tomasz: this used to live in the monolith, ported almost verbatim
with src as (
  select
    tree_id,
trim(country) as country,
trim(status) as status,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_tree`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tree_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tree_id,
country,
status,
amount,
  created_at
from deduped
