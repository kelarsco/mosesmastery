# Store scanner: setup (about 3 minutes)

The page `audit.html` needs the small server function in `supabase/functions/scan/index.ts` to show its report in **under 15 seconds**.
Without it the page falls back to Google PageSpeed Insights alone, which often takes 20 to 60+ seconds on Shopify stores. Browsers are not allowed to read another store's page, so a server has to.

What the function checks (all from the store's public pages, in parallel): Trust & Credibility, Conversion Signals, Product Page SEO, SEO Basics, Mobile Experience, Technical Health and Marketing Tools. Page Speed and UX & Accessibility still come from Google PageSpeed Insights and fill in on the page by themselves when Google finishes.

## Deploy or redeploy (no tools to install)
1. Open your Supabase project, then **Edge Functions**.
2. First time: **Deploy a new function**, then **Via Editor**, and name it exactly `scan`. Updating: open the existing `scan` function and its code editor.
3. Replace everything in the editor with the full contents of `supabase/functions/scan/index.ts` and click **Deploy**.
4. Open the function's **Settings** tab and make sure **Verify JWT with legacy secret** is OFF, then **Save changes**. The site uses a new-style publishable key, which the legacy JWT check rejects (401). The function protects itself with a CORS allow-list and a private-address block.
5. Reload `audit.html` and scan a store. Most of the report should appear within a few seconds.

It only reads public pages, refuses private and internal addresses, stores nothing, answers requests only from mosesmastery.com, and gives up after 11 seconds.

## Optional: PageSpeed API key
Without a key Google limits requests. Create a free "PageSpeed Insights API" key in Google Cloud, restrict it to `https://www.mosesmastery.com/*`, and paste it into `psiKey` in `js/config.js`.
