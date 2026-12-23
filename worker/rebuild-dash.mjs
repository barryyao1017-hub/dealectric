// Rebuild the click cache dash_hc from a past Pacific day with the filter in src/dash-cache.js (the cron only redoes
// yesterday and today). Prints SQL; run it with wrangler from worker/:
//   node rebuild-dash.mjs 2026-10-28 > /tmp/rebuild.sql && npx wrangler d1 execute dealectric --remote --file /tmp/rebuild.sql
//   --views   rebuild dash_hv (page views) first as well
//   --select  print only the click filter as a SELECT of ids, to compare a changed filter with the live table first
import { DASH_SQL } from "./src/dash-cache.js";

const day = process.argv[2];
if (!/^20\d\d-\d\d-\d\d$/.test(day || "")) throw new Error("usage: node rebuild-dash.mjs YYYY-MM-DD [--views] [--select]");
const from = (sql) => sql.replaceAll(DASH_SQL.SINCE_DAY, `date('${day}')`);
const clicks = from(DASH_SQL.REFRESH_HC);
if (process.argv.includes("--select")) {
  console.log(clicks.replace(/INSERT INTO dash_hc SELECT \* FROM hc$/, "SELECT id FROM hc"));
} else {
  const views = process.argv.includes("--views")
    ? [`DELETE FROM dash_hv WHERE day >= '${day}'`, from(DASH_SQL.REFRESH_HV)] : [];
  console.log([...views, `DELETE FROM dash_hc WHERE day >= '${day}'`, clicks].join(";\n") + ";");
}
