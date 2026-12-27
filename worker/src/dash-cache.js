// Dashboard cache (2026-11-17, Barry: "fix it" after D1 hit its free 5M rows/day read cap on 11-15).
// The sales dashboard (claude.ai artifact TpCiDy6fNvUTHaifH3LyWA) re-derived "which clicks and page views are people"
// from all history in each of its nine queries, about 136k rows read per refresh. dash_hc / dash_hv hold exactly the
// hc / hv rows of those queries; the dashboard reads them for past days and computes only today live (~28k per refresh).
// This cron step recomputes yesterday and today every 30 minutes, so a later bot_like re-flag of a recent row lands.
// Older days stay as cached: after a backfill that re-judges older rows, rebuild both tables (worker/README.md).
// The SQL is the dashboard's own hc / hv definition, limited to rows since yesterday 00:00 Pacific (index-bound).
const SINCE_DAY = "date(datetime('now', '-8 hours'), '-1 day')";

// US home and mobile networks (AS numbers): Comcast, AT&T, Verizon, T-Mobile, Charter, Cox, CenturyLink, Frontier,
// Altice, Cable One, Mediacom, Windstream, RCN, Google Fiber.
const US_HOME_NETWORKS = "7922, 7018, 701, 6167, 22394, 21928, 20115, 20001, 11427, 33363, 10796, 11426, 12271, 7843, 11351, 20057, 22773, 209, 5650, 6128, 19108, 11492, 30036, 7029, 6079, 16591";

const REFRESH_HC = `WITH seen AS (SELECT user_agent AS ua, IFNULL(country, '') AS country, date(datetime(ts, '-8 hours')) AS day,
            COALESCE(MAX(CASE WHEN platform NOT IN ('internal', 'direct') THEN platform END), 'direct') AS platform
          FROM pageviews INDEXED BY pageviews_ts WHERE ts >= strftime('%Y-%m-%dT%H:%M:%S', date(datetime('now', '-8 hours'), '-1 day'), '+8 hours') AND bot_like = 0 GROUP BY 1, 2, 3),
burst AS (SELECT user_agent AS ua, IFNULL(country, '') AS country, IFNULL(asn, 0) AS asn, date(datetime(ts, '-8 hours')) AS day, COUNT(DISTINCT slug) AS offers FROM clicks INDEXED BY clicks_ts
          WHERE ts >= strftime('%Y-%m-%dT%H:%M:%S', date(datetime('now', '-8 hours'), '-1 day'), '+8 hours') AND kind = 'redirect' AND bot_like = 0 GROUP BY 1, 2, 3, 4 HAVING COUNT(DISTINCT slug) >= 5),
-- The browsers that opened a page as a person, network included (dash_hv is refreshed just before this runs).
here AS (SELECT DISTINCT visitor FROM dash_hv WHERE day >= date(datetime('now', '-8 hours'), '-1 day')),
-- One agent following our own pages' links from 5+ networks where it never opened a page: a crawler behind rotating
-- networks (2026-12-20: 45 networks, 44 products, counted as 55 of the week's 114 clicks; DLC-455).
spread AS (SELECT substr(user_agent, 1, 300) AS ua, date(datetime(ts, '-8 hours')) AS day FROM clicks INDEXED BY clicks_ts
          WHERE ts >= strftime('%Y-%m-%dT%H:%M:%S', date(datetime('now', '-8 hours'), '-1 day'), '+8 hours') AND kind = 'redirect' AND bot_like = 0 AND referrer LIKE 'https://dealectric.com%'
            AND date(datetime(ts, '-8 hours')) || '|' || IFNULL(substr(user_agent, 1, 300), '') || '|' || IFNULL(country, '') || '|' || IFNULL(asn, 0) NOT IN (SELECT visitor FROM here)
          GROUP BY 1, 2 HAVING COUNT(DISTINCT asn) >= 5),
hc AS (
  SELECT c.*, date(datetime(c.ts, '-8 hours')) AS day,
    CASE
      WHEN c.tag LIKE 'chatgpt%' THEN 'chatgpt'
      WHEN c.tag IN ('muse', 'ref:muse', 'ref:meta.ai', 'meta.ai') THEN 'muse'
      WHEN c.tag IN ('ref:meta-app', 'meta-app') THEN 'meta'
      WHEN c.tag = 'duckassist' THEN 'duckduckgo'
      WHEN c.tag LIKE 'ref:%' THEN substr(c.tag, 5)
      WHEN c.tag <> '' THEN c.tag
      WHEN c.referrer LIKE '%perplexity.ai%' THEN 'perplexity'
      WHEN c.referrer LIKE '%meta.ai%' OR c.referrer LIKE '%muse.ai%' THEN 'muse'   -- a /go/ link tapped inside Meta AI arrives from l.meta.ai (5 clicks and a $427.68 order were filed as direct until 2026-12-26)
      WHEN c.referrer LIKE '%claude.ai%' THEN 'claude'
      WHEN c.referrer LIKE '%gemini.google%' THEN 'gemini'
      WHEN c.referrer LIKE '%copilot.microsoft%' THEN 'copilot'
      WHEN c.referrer LIKE '%google.%' THEN 'google'
      WHEN c.referrer LIKE '%bing.com%' THEN 'bing'
      WHEN c.referrer LIKE 'https://dealectric.com%' THEN COALESCE((SELECT platform FROM seen WHERE seen.ua = substr(c.user_agent, 1, 300)
             AND seen.country = IFNULL(c.country, '') AND seen.day = date(datetime(c.ts, '-8 hours'))), 'direct')
      ELSE 'direct' END AS platform,
    CASE WHEN c.referrer LIKE 'https://dealectric.com/%'
         THEN replace(rtrim(CASE WHEN instr(substr(c.referrer, 24), '?') > 0
                                 THEN substr(substr(c.referrer, 24), 1, instr(substr(c.referrer, 24), '?') - 1)
                                 ELSE substr(c.referrer, 24) END, '/'), '.html', '')
         ELSE COALESCE(o.page, c.slug) END AS page,
    COALESCE(o.brand, '') AS brand
  FROM (SELECT clicks.*, lower(CASE WHEN instr(x, '&') > 0 THEN substr(x, 1, instr(x, '&') - 1) ELSE x END) AS tag
        FROM (SELECT clicks.*, COALESCE(NULLIF(utm_source, ''),
                CASE WHEN referrer LIKE '%utm_source=%' THEN substr(referrer, instr(referrer, 'utm_source=') + 11) END, '') AS x
              FROM clicks INDEXED BY clicks_ts WHERE ts >= strftime('%Y-%m-%dT%H:%M:%S', date(datetime('now', '-8 hours'), '-1 day'), '+8 hours') AND kind = 'redirect' AND bot_like = 0) clicks) c
  LEFT JOIN meta_offers o ON o.slug = c.slug
  WHERE c.kind = 'redirect' AND c.bot_like = 0 AND IFNULL(c.verified_bot, '') = '' AND IFNULL(c.method, 'GET') = 'GET'
    AND length(IFNULL(c.user_agent, '')) >= 60 AND c.user_agent NOT LIKE '%HeadlessChrome%'
    AND c.user_agent NOT LIKE '%Nexus 5X%' AND c.user_agent NOT LIKE '%iPhone OS 13_2_3%'
    AND c.user_agent NOT LIKE '%dealectric-%' AND IFNULL(c.query, '') NOT LIKE '%dlc_check%'
    AND IFNULL(c.utm_source, '') NOT IN ('test-probe', 'claude-check')
    -- A person's click names where it came from: an assistant's tag, an outside referrer, or one of our pages that the
    -- same browser opened that day on the same network. Two rescues, both measured against real orders (DLC-455):
    -- a US browser that opened a page on another network that day, unless its agent is in "spread"; and a click with no
    -- referrer from a US home or mobile network, which is how a phone or desktop app opens a link (131 such clicks
    -- 11-15..12-23 made 4 orders, the same rate as tagged clicks). Other clicks without a source are crawlers.
    AND (c.tag <> '' OR (IFNULL(c.referrer, '') <> '' AND c.referrer NOT LIKE 'https://dealectric.com%')
         OR (c.referrer LIKE 'https://dealectric.com%' AND (
               date(datetime(c.ts, '-8 hours')) || '|' || IFNULL(substr(c.user_agent, 1, 300), '') || '|' || IFNULL(c.country, '') || '|' || IFNULL(c.asn, 0) IN (SELECT visitor FROM here)
               OR (c.country = 'US' AND EXISTS (SELECT 1 FROM seen WHERE seen.ua = substr(c.user_agent, 1, 300)
                     AND seen.country = 'US' AND seen.day = date(datetime(c.ts, '-8 hours')))
                   AND NOT EXISTS (SELECT 1 FROM spread WHERE spread.ua = substr(c.user_agent, 1, 300)
                     AND spread.day = date(datetime(c.ts, '-8 hours'))))))
         OR (IFNULL(c.referrer, '') = '' AND c.country = 'US' AND c.asn IN (${US_HOME_NETWORKS}) AND c.user_agent NOT LIKE '%X11; Linux%'))
    -- One browser (agent + country + network) opening 5+ different offers in a day is a link checker, not a shopper.
    -- The network is in the key since 2026-12-04 (DLC-420): shared iPhone/Android agents pooled different shoppers.
    -- ChatGPT's own tag gets 15: on a busy day several iPhones on one carrier reach 5 (11-19: one of them bought).
    AND NOT EXISTS (SELECT 1 FROM burst WHERE burst.ua = c.user_agent AND burst.country = IFNULL(c.country, '')
               AND burst.asn = IFNULL(c.asn, 0) AND burst.day = date(datetime(c.ts, '-8 hours'))
               AND burst.offers >= CASE WHEN c.tag LIKE 'chatgpt%' THEN 15 ELSE 5 END)
)
INSERT INTO dash_hc SELECT * FROM hc`;

// A view that names our home page as its referrer from a browser that never opened the home page that day is a scraper
// with a forged referrer, not a shopper walking the site (learning loop review 2026-12-19: 131 such views 12-08..12-17,
// one page each, from rotating networks in ~30 countries; 1 of those browsers had opened the home page). Left out here
// so the dashboard, the learning loop and the page flow's ledger all stop counting them as "internal" visitors.
const REFRESH_HV = `WITH home AS (
  SELECT DISTINCT date(datetime(ts, '-8 hours')) || '|' || IFNULL(user_agent, '') || '|' || IFNULL(country, '') || '|' || IFNULL(asn, 0) AS visitor
  FROM pageviews INDEXED BY pageviews_ts WHERE ts >= strftime('%Y-%m-%dT%H:%M:%S', date(datetime('now', '-8 hours'), '-1 day'), '+8 hours') AND bot_like = 0 AND IFNULL(page, '') = ''
),
hv AS (
  SELECT p.*, date(datetime(p.ts, '-8 hours')) AS day,
    date(datetime(p.ts, '-8 hours')) || '|' || IFNULL(p.user_agent, '') || '|' || IFNULL(p.country, '') || '|' || IFNULL(p.asn, 0) AS visitor
  FROM pageviews p INDEXED BY pageviews_ts WHERE p.ts >= strftime('%Y-%m-%dT%H:%M:%S', date(datetime('now', '-8 hours'), '-1 day'), '+8 hours') AND p.bot_like = 0
    AND NOT (p.platform = 'internal' AND p.referrer = 'https://dealectric.com/' AND IFNULL(p.page, '') <> ''
             AND date(datetime(p.ts, '-8 hours')) || '|' || IFNULL(p.user_agent, '') || '|' || IFNULL(p.country, '') || '|' || IFNULL(p.asn, 0) NOT IN (SELECT visitor FROM home))
)
INSERT INTO dash_hv SELECT * FROM hv`;

export async function refreshDashCache(env) {
  await env.DB.batch([
    // views first: the click filter reads the visitors in dash_hv
    env.DB.prepare(`DELETE FROM dash_hv WHERE day >= ${SINCE_DAY}`),
    env.DB.prepare(REFRESH_HV),
    env.DB.prepare(`DELETE FROM dash_hc WHERE day >= ${SINCE_DAY}`),
    env.DB.prepare(REFRESH_HC),
  ]);
}

export const DASH_SQL = { REFRESH_HC, REFRESH_HV, SINCE_DAY };
