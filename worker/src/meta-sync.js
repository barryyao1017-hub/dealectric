// Statements that copy worker/src/dash-meta.json (bound as ?1) into the meta_* tables (DLC-473, 2026-12-20).
// Until 12-20 every sync emptied the four tables and inserted every row again: ~4,200 rows written per commit that
// touched the file, ~50k a day, half of D1's free 100k daily writes. Now a sync writes only what changed: a row the
// file no longer has is deleted, a new row is inserted, and a row whose values differ is updated; an unchanged row is
// read, not written. The tables end up exactly as the old wipe-and-reload left them (worker/test/meta-sync-test.py).

// Rows the file no longer has.
const gone = (table, key, list) =>
  `DELETE FROM ${table} WHERE ${key} NOT IN (SELECT json_extract(value, '$.${key}') FROM json_each(?1, '$.${list}')
     WHERE json_extract(value, '$.${key}') IS NOT NULL)`;

// Insert new rows, update changed ones, leave equal ones alone. The old INSERT OR REPLACE let a later duplicate key in
// the file win; DO UPDATE keeps that. "WHERE true" is SQLite's required marker between a SELECT and ON CONFLICT.
const upsert = (table, key, cols, list) => {
  const others = cols.filter((c) => c !== key);
  return `INSERT INTO ${table} (${cols.join(", ")})
    SELECT ${cols.map((c) => `json_extract(value, '$.${c}')`).join(", ")} FROM json_each(?1, '$.${list}') WHERE true
    ON CONFLICT (${key}) DO UPDATE SET ${others.map((c) => `${c} = excluded.${c}`).join(", ")}
    WHERE ${others.map((c) => `${table}.${c} IS NOT excluded.${c}`).join(" OR ")}`;
};

export const META_SQL = [
  gone("meta_pages", "page", "pages"),
  upsert("meta_pages", "page", ["page", "kind", "topic", "experiment", "hypothesis", "batch", "published", "brand"], "pages"),
  gone("meta_brands", "brand", "brands"),
  upsert("meta_brands", "brand", ["brand", "network", "rate", "topic", "experiment", "hypothesis", "added"], "brands"),
  gone("meta_offers", "slug", "offers"),
  upsert("meta_offers", "slug", ["slug", "brand", "page", "network"], "offers"),
  // Aliases: the old INSERT OR IGNORE kept the first brand that claimed an alias, so pick that one before comparing.
  `DELETE FROM meta_brand_alias WHERE alias NOT IN (SELECT a.value FROM json_each(?1, '$.brands') b, json_each(b.value, '$.aliases') a
     WHERE a.value IS NOT NULL)`,
  `INSERT INTO meta_brand_alias (alias, brand)
    SELECT alias, brand FROM (SELECT a.value AS alias, json_extract(b.value, '$.brand') AS brand, MIN(b.key * 100000 + a.key) AS first
      FROM json_each(?1, '$.brands') b, json_each(b.value, '$.aliases') a WHERE a.value IS NOT NULL GROUP BY a.value) WHERE true
    ON CONFLICT (alias) DO UPDATE SET brand = excluded.brand WHERE meta_brand_alias.brand IS NOT excluded.brand`,
];
