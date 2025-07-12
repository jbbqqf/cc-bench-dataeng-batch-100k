-- dim_product.sql
-- staging.catalog -> marts.dim_product
--
-- Product dimension. Thin wrapper over staging.catalog for now -- mainly exists
-- so marts can join to a stable surrogate key instead of the vendor sku, which
-- has changed format twice already.
--   -- dilip, 2025-04

create or replace table `orbit-data-staging.orbit_marts.dim_product`
cluster by category
as
select
    -- surrogate key: stable hash of the vendor sku
    to_hex(md5(sku))            as product_key,
    sku,
    product_name,
    category,
    list_price,
    is_active,
    case
        when list_price >= numeric '100' then 'premium'
        when list_price >= numeric '25'  then 'mid'
        else 'value'
    end                         as price_band
from `orbit-data-staging.orbit_staging.catalog`
;
