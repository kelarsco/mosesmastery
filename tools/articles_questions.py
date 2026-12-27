"""Articles that answer questions store owners ask in public communities (researched 27 December 2026).
Every figure links to its source. Merchant quotes link to the thread. No client results, no promised outcomes."""

QUESTIONS = [
{
"slug": "shopify-traffic-but-no-sales",
"ctitle": "Shopify store getting traffic but no sales: find the cause",
"chi": ["traffic", "no sales"],
"title": "Shopify Store Getting Traffic but No Sales? Find the Real Cause First",
"cover": "SALES", "hi": ["No", "Sales?"], "tag": "CRO",
"desc": "Getting traffic but no sales on Shopify? Check if the visitors are real, if you have enough of them, and which step they leave at. Then fix that one step.",
"mins": 8, "date": "2026-12-28",
"body": """
<p>If your Shopify store gets traffic but no sales, one of four things is wrong: the visitors are not real people, there are too few of them to judge, they are the wrong people, or something in the store stops them. Check in that order. Changing your theme before you know which one it is usually wastes the month.</p>

<p>This is one of the most repeated questions in the Shopify Community. One owner wrote <a href="https://community.shopify.com/t/i-have-600-session-but-no-sale-how-to-solve-the-problem/555262" rel="noopener">"I have 600 session but no sale how to solve the problem"</a>. After replies from other merchants, they reported that about 99% of those sessions looked like bots. The store also had weak photos, missing business details and a price well above a known retailer. That is typical: the first answer is about traffic, and the second is about trust.</p>

<h2 id="real">1. Are your visitors real people?</h2>
<p><strong>Short answer:</strong> Look at where sessions come from and what they do. Many visits from one city, with no product views, are often bots.</p>
<p>In Shopify Analytics, open your sessions by location and by traffic source. Be suspicious when you see:</p>
<ul>
<li><strong>A country or city you do not sell to.</strong> Merchants often report Ashburn and Council Bluffs in the United States. Both are home to large data centers, so visits from there are often software and not shoppers.</li>
<li><strong>A sudden jump with no reason.</strong> You ran no ad, sent no email and nobody posted about you.</li>
<li><strong>Sessions with no activity.</strong> Shopify says its reports can include sessions with no detected browser activity. Set the <a href="https://help.shopify.com/en/manual/reports-and-analytics/discrepancies" rel="noopener">Session browser activity filter</a> to Detected and see how many visits remain.</li>
</ul>
<p>Use the number that remains for everything below.</p>

<h2 id="enough">2. Do you have enough visitors to judge?</h2>
<p><strong>Short answer:</strong> With under about 200 real visitors, no sales can simply be chance.</p>
<p>Shopify's <a href="https://www.shopify.com/blog/ecommerce-conversion-rate" rel="noopener">conversion rate guide</a> quotes Statista: 1.4% of ecommerce visits worldwide became purchases in the first quarter of 2026. We used that rate to work out how often a perfectly average store would still have zero orders:</p>
<table class="stack"><thead><tr><th>Real visits</th><th>Orders to expect at 1.4%</th><th>Chance of zero orders anyway</th></tr></thead><tbody>
<tr><td data-label="Real visits"><strong>50</strong></td><td data-label="Orders to expect at 1.4%">Less than 1</td><td data-label="Chance of zero orders anyway">About 49%</td></tr>
<tr><td data-label="Real visits"><strong>100</strong></td><td data-label="Orders to expect at 1.4%">1 to 2</td><td data-label="Chance of zero orders anyway">About 24%</td></tr>
<tr><td data-label="Real visits"><strong>200</strong></td><td data-label="Orders to expect at 1.4%">About 3</td><td data-label="Chance of zero orders anyway">About 6%</td></tr>
<tr><td data-label="Real visits"><strong>300</strong></td><td data-label="Orders to expect at 1.4%">About 4</td><td data-label="Chance of zero orders anyway">About 1.5%</td></tr>
</tbody></table>
<p>So 100 visits and no order proves very little. At 300 real visits and no order, something is wrong. Expensive products need more visits, because they convert less. The same guide lists luxury and jewelry well below 1%.</p>

<h2 id="step">3. Which step do they leave at?</h2>
<p><strong>Short answer:</strong> Find the first step where almost everyone disappears, and work only on that step.</p>
<p>Shopify Analytics shows how many sessions added to cart, reached checkout and bought. Match what you see to this table:</p>
<table class="stack"><thead><tr><th>What you see</th><th>What it usually means</th><th>Fix first</th></tr></thead><tbody>
<tr><td data-label="What you see">They leave after one page</td><td data-label="What it usually means">Wrong visitors, a slow page, or a page that does not match the ad</td><td data-label="Fix first">The ad or search that brings them, then speed</td></tr>
<tr><td data-label="What you see">They view products but nobody adds to cart</td><td data-label="What it usually means">Price, photos, or missing answers</td><td data-label="Fix first">The product page</td></tr>
<tr><td data-label="What you see">They add to cart but do not start checkout</td><td data-label="What it usually means">Delivery cost or time comes as a surprise</td><td data-label="Fix first">The cart and your shipping offer</td></tr>
<tr><td data-label="What you see">They start checkout but do not pay</td><td data-label="What it usually means">Trust, payment options, or a fault</td><td data-label="Fix first">Place a test order on a phone</td></tr>
</tbody></table>

<h2 id="wrong">4. Are they the right visitors?</h2>
<p><strong>Short answer:</strong> A thousand curious people are worth less than fifty who were already looking for your product.</p>
<p>Two common traps:</p>
<ul>
<li><strong>An ad set to bring traffic.</strong> If the campaign goal is clicks or views, the platform finds people who click, not people who buy. Our guide to <a href="../meta-ads-for-shopify-stores/">Meta ads for Shopify</a> explains which goal to choose.</li>
<li><strong>Posts that entertain but do not sell.</strong> A funny video can send thousands of visitors with no interest in the product. Compare conversion by traffic source before you judge the store.</li>
</ul>

<h2 id="stop">5. What stops real shoppers from buying?</h2>
<p><strong>Short answer:</strong> Mostly extra costs, slow delivery and doubt about the store.</p>
<p>Baymard Institute asks US shoppers why they left a checkout. In its <a href="https://baymard.com/blog/cart-abandonment-rate" rel="noopener">current list</a>, leaving out people who were only browsing, the top reasons are:</p>
<table class="stack"><thead><tr><th>Reason</th><th>Share of shoppers</th><th>What to do on your store</th></tr></thead><tbody>
<tr><td data-label="Reason">Extra costs were too high</td><td data-label="Share of shoppers">40%</td><td data-label="What to do on your store">Show delivery cost on the product page and in the cart</td></tr>
<tr><td data-label="Reason">Delivery was too slow</td><td data-label="Share of shoppers">20%</td><td data-label="What to do on your store">Give a real delivery range near the buy button</td></tr>
<tr><td data-label="Reason">Did not trust the site with card details</td><td data-label="Share of shoppers">19%</td><td data-label="What to do on your store">Add contact details, policies and real reviews</td></tr>
<tr><td data-label="Reason">Had to create an account</td><td data-label="Share of shoppers">18%</td><td data-label="What to do on your store">Allow guest checkout</td></tr>
<tr><td data-label="Reason">Checkout was too long</td><td data-label="Share of shoppers">17%</td><td data-label="What to do on your store">Turn on Shop Pay, Apple Pay and Google Pay</td></tr>
</tbody></table>
<p>New stores have one extra problem. Nobody knows you yet. Search your exact product and look at the price, delivery time and reviews a shopper sees elsewhere. If a store they already know sells the same item for less, better design will not fix that. A bundle, a clearer guarantee or a product they cannot find elsewhere might.</p>

<h2 id="plan">6. A simple plan for the next seven days</h2>
<ol>
<li><strong>Day 1:</strong> Filter out bot sessions and write down your real visits.</li>
<li><strong>Day 2:</strong> Place a full order on your phone, using a real payment method. Refund it after.</li>
<li><strong>Day 3:</strong> Find the step where most people leave.</li>
<li><strong>Days 4 and 5:</strong> Fix that one step on your best selling or most viewed product.</li>
<li><strong>Day 6:</strong> Ask three people who have never seen the store to buy something while you watch. Do not help them.</li>
<li><strong>Day 7:</strong> Fix what confused them, then leave the store alone and collect new visits.</li>
</ol>
<p>Change one thing at a time. If you change ten things and a sale arrives, you will not know which one worked.</p>

<h2 id="help">7. When should you get help?</h2>
<p>If you have several hundred real visits, a working checkout and still no orders, a second pair of eyes is worth it. Start with our <a href="../../audit.html">free store audit</a>. For a full review with a written list of fixes, see our <a href="../../services/shopify-conversion-rate-optimization/">Shopify CRO audit</a>, or <a href="../../contact.html">send us your store link</a>. We cannot promise a number of sales, because price, product and traffic matter as much as the page.</p>

<h2 id="faq">Common questions</h2>
<h3>How many visitors do I need to get my first Shopify sale?</h3>
<p>At the 1.4% average Shopify quotes from Statista, about 70 real visits bring one order. It is an average, so a store can easily pass 200 visits before the first order and still be normal.</p>
<h3>Why do I get add to carts but no sales?</h3>
<p>Usually because the full cost or delivery time appears late, or because checkout fails for some shoppers. Show delivery cost before the cart and place a test order on a phone.</p>
<h3>Is my Shopify traffic fake?</h3>
<p>Some of it may be. Check sessions by city, look for sudden jumps, and set the Session browser activity filter to Detected in Shopify Analytics to remove visits with no browser activity.</p>
<h3>Should I change my theme if I have no sales?</h3>
<p>Not first. A new theme does not fix wrong visitors, a high price or a surprise delivery cost. Find the step where people leave, then decide.</p>
<h3>Should I lower my prices?</h3>
<p>Only if shoppers view the product, understand it and still do not add it to the cart, and the same item costs less elsewhere. Test a bundle or free delivery over a set amount before cutting the price.</p>
"""
},
{
"slug": "shopify-fake-abandoned-checkouts",
"ctitle": "Fake abandoned checkouts on Shopify: stop the bots",
"chi": ["Fake", "checkouts"],
"title": "Fake Abandoned Checkouts on Shopify: What the Bots Want and How to Stop Them",
"cover": "BOTS", "hi": ["Fake", "Checkouts"], "tag": "Security",
"desc": "Hundreds of fake abandoned checkouts on Shopify? Learn what card testing bots are doing, what to do today, how to clean up and what does not work.",
"mins": 8, "date": "2026-12-28",
"body": """
<p>Hundreds of fake abandoned checkouts on Shopify usually mean bots are using your store, often to test stolen card numbers. Your store has probably not been hacked. Today, pause your abandoned checkout messages, switch to manual payment capture, find the product or link the bots use, and send Shopify Support examples while the attack is still running.</p>

<p>Merchants discussed this all through 2026. One thread about a <a href="https://community.shopify.com/t/card-testing-bot-attack-flooding-our-store-with-hundreds-of-fake-abandoned-checkouts-no-way-to-remove-them/591154" rel="noopener">flood of fake checkouts</a> started in March and was still active in August. We read it and <a href="https://community.shopify.com/t/bot-attach-on-abandoned-checkout/714929" rel="noopener">a similar one from November</a>. Nobody in either thread confirmed one complete cure, so be careful with any app that promises one. Several steps do reduce the damage.</p>

<h2 id="why">1. What do the bots want?</h2>
<p><strong>Short answer:</strong> Most want to find out which stolen cards still work. Your store is only the testing machine.</p>
<p>Shopify's <a href="https://help.shopify.com/en/manual/payments/fraud-prevention/preventing-fraud" rel="noopener">fraud guide</a> describes card testing as automated scripts that run many small payments to find valid cards. Those cards are then used for bigger purchases or sold. That is why bots prefer your cheapest item. In one <a href="https://community.shopify.com/t/abandoned-checkouts-from-bots/573864" rel="noopener">community thread</a>, they mostly bought the shipping protection add on.</p>
<p>It hurts you in four ways, even when no order goes through:</p>
<ul>
<li>Your cart emails and texts go to strangers, which harms your sender reputation.</li>
<li>Junk contacts fill your email tool, and you may pay for them.</li>
<li>Your conversion rate and abandoned checkout numbers stop meaning anything.</li>
<li>Shopify warns that a surge of declined cards can lower approval rates for your real customers.</li>
</ul>

<h2 id="signs">2. Is it a bot or a real customer?</h2>
<p><strong>Short answer:</strong> One strange checkout is a person. Fifty that look alike are a bot.</p>
<table class="stack"><thead><tr><th>Look at</th><th>Bot pattern</th><th>Real shopper</th></tr></thead><tbody>
<tr><td data-label="Look at"><strong>Timing</strong></td><td data-label="Bot pattern">Many in minutes, often at night</td><td data-label="Real shopper">Spread through the day</td></tr>
<tr><td data-label="Look at"><strong>Product</strong></td><td data-label="Bot pattern">Always the same cheap item</td><td data-label="Real shopper">Mixed products</td></tr>
<tr><td data-label="Look at"><strong>Email</strong></td><td data-label="Bot pattern">Random letters, or a new address each time</td><td data-label="Real shopper">Looks like a name</td></tr>
<tr><td data-label="Look at"><strong>Address</strong></td><td data-label="Bot pattern">The same few addresses with different names</td><td data-label="Real shopper">Matches the customer</td></tr>
<tr><td data-label="Look at"><strong>Payment</strong></td><td data-label="Bot pattern">Several failed attempts</td><td data-label="Real shopper">One or two attempts</td></tr>
</tbody></table>

<h2 id="today">3. What should you do today?</h2>
<p><strong>Short answer:</strong> Protect your money and your sender reputation first, then collect evidence.</p>
<ol>
<li><strong>Pause abandoned checkout emails and texts.</strong> Do this in Shopify and in any email or SMS app.</li>
<li><strong>Switch to manual payment capture.</strong> Go to Settings, then Payments, and choose Manually. You can then review an order before you take the money. With Shopify Payments you normally have <a href="https://help.shopify.com/en/manual/payments/payment-authorization" rel="noopener">7 days to capture</a>, so check orders daily. If you sell digital products, delivery may wait until you capture.</li>
<li><strong>Turn on the card checks.</strong> In your Shopify Payments fraud settings, decline payments that fail the CVV check, and consider the postcode check (AVS).</li>
<li><strong>Find the target.</strong> Look for the one product, variant or cart link that repeats in the fake checkouts.</li>
<li><strong>Do not ship anything suspicious.</strong> Cancel and refund high risk orders before you fulfill them.</li>
<li><strong>Contact Shopify Support while it is happening.</strong> Send your store address, times, and five to ten example checkouts. In April 2026 a Shopify checkout product manager asked merchants in the first thread above to do exactly this.</li>
</ol>

<h2 id="block">4. How do you make your store a harder target?</h2>
<p><strong>Short answer:</strong> Remove what makes it easy: the cheap item, the fixed link and the instant approval.</p>
<ul>
<li><strong>Change the variant.</strong> If the bots reuse one cart link, duplicate the product, publish the copy and archive the original. The old link then stops working. This was the most repeated advice in the November thread. If that product page ranks on Google, redirect the old address to the new one.</li>
<li><strong>Hide very cheap or free items for a while.</strong> Unpublish free samples, small add ons and low value gift cards until the attack ends.</li>
<li><strong>Ask customers to sign in, for a short time.</strong> It slows bots, but it also costs real sales. Baymard lists forced accounts among the main <a href="https://baymard.com/blog/cart-abandonment-rate" rel="noopener">reasons shoppers leave</a>, so turn it off again after the attack.</li>
<li><strong>Use Shopify Flow.</strong> Tag, hold or cancel orders that match the pattern, such as high risk plus the cheap product.</li>
<li><strong>Block repeats.</strong> Shopify's Fraud Control app can block specific emails, IP addresses or billing details. Bots change these often, so treat it as one layer.</li>
</ul>

<h2 id="fails">5. What does not work well?</h2>
<ul>
<li><strong>Relying on hCaptcha alone.</strong> Merchants had it turned on and were still hit. As one of the replies in the November thread explains, it covers the forms on your storefront and not the checkout.</li>
<li><strong>Blocking one country.</strong> Bots can appear to come from almost anywhere, and you may block real customers.</li>
<li><strong>Installing three blocker apps at once.</strong> They slow the store and can conflict. Try one, measure for a week, then decide.</li>
<li><strong>Handing your admin password to a stranger who offers a fix.</strong> Use <a href="../shopify-agency-or-freelancer/">limited collaborator access</a> instead.</li>
</ul>

<h2 id="clean">6. How do you clean up afterwards?</h2>
<p><strong>Short answer:</strong> Clean your customer list and email tool before you send another campaign.</p>
<p>On June 16, 2026, Shopify <a href="https://changelog.shopify.com/posts/reduced-bot-noise-in-abandoned-checkouts" rel="noopener">announced a change</a>: when bots test stolen cards and do not complete payment, it no longer creates an abandoned checkout. Merchants still reported new floods after that date, so do not assume the problem is gone. Then:</p>
<ol>
<li>Filter customers by the dates of the attack, with no orders. Check a sample by hand, then tag or delete the fake ones.</li>
<li>Do the same in your email app, because deleting a contact in Shopify may not remove it there.</li>
<li>Write the attack dates down, so nobody compares next month with a false number.</li>
<li>Turn your <a href="../shopify-abandoned-cart-emails/">abandoned cart emails</a> back on.</li>
</ol>

<h2 id="help">7. When should you get help?</h2>
<p>Get help if the attack lasts more than a few days, if fake orders are being paid, or if you do not have time to review orders by hand. We set up <a href="../../services/ai-automation-for-shopify/">Shopify Flow rules and store automations</a> that tag and hold suspicious orders for a person to check. <a href="../../contact.html">Tell us what you are seeing</a>. We cannot promise to stop every bot, and nobody honestly can.</p>

<h2 id="faq">Common questions</h2>
<h3>Have I been hacked if I see fake abandoned checkouts?</h3>
<p>Probably not. The bots use your public checkout like any visitor would. It is still wise to turn on two step authentication and remove staff accounts and apps you do not use.</p>
<h3>Will I be charged for failed card tests?</h3>
<p>It depends on your payment provider and plan, so check your payout details. The larger risk is a test that succeeds, because the real cardholder can file a chargeback.</p>
<h3>Can I delete abandoned checkouts in Shopify?</h3>
<p>Merchants in the 2026 threads reported no way to delete them in bulk from the admin. You can filter them out of view and clean the customer records they created.</p>
<h3>Should I refund a fake order that was paid?</h3>
<p>Yes, if you are confident it is fraud and you have not shipped it. Refund or cancel it quickly. Shopify notes that canceling does not always stop the bank from opening a chargeback.</p>
<h3>Do small stores get attacked?</h3>
<p>Yes. Bots look for a checkout that is easy to use, not a famous brand.</p>
"""
},
{
"slug": "sell-on-chatgpt-with-shopify",
"ctitle": "How to sell on ChatGPT with Shopify",
"chi": ["ChatGPT", "Shopify"],
"title": "How to Sell on ChatGPT with Shopify: Get Your Products Ready to Be Found",
"cover": "ChatGPT", "hi": ["Sell", "ChatGPT"], "tag": "AI",
"desc": "How to sell on ChatGPT with Shopify: who is eligible, what it costs, how to check your settings, and how to write product data an AI assistant can use.",
"mins": 7, "date": "2026-12-28",
"body": """
<p>To sell on ChatGPT with Shopify, your store must sell to customers in the United States, your products must qualify for Shopify Catalog, and your store policies must be filled in. Eligible stores are included by default and there is no extra ChatGPT fee. Check your status in your Shopify admin under Sales channels, then Agentic. After that, the work is clear and complete product data.</p>

<p>Store owners keep asking whether they need an app, a feed or a paid listing to appear in ChatGPT. For most Shopify stores the answer is no. In March 2026 <a href="https://openai.com/index/powering-product-discovery-in-chatgpt/" rel="noopener">OpenAI said</a> Shopify product data reaches ChatGPT through Shopify Catalog, with no extra work for each merchant. We checked the rules below against Shopify's help pages in December 2026. They change often, so check again before a big decision.</p>

<h2 id="eligible">1. Is your store eligible?</h2>
<p><strong>Short answer:</strong> You can be based anywhere, but you must sell to US customers and meet the Shopify Catalog rules.</p>
<table class="stack"><thead><tr><th>Requirement</th><th>Where to check it</th></tr></thead><tbody>
<tr><td data-label="Requirement">You sell to customers in the United States</td><td data-label="Where to check it">Settings, Markets and Shipping</td></tr>
<tr><td data-label="Requirement">Terms of service, privacy policy and return policy are complete</td><td data-label="Where to check it">Settings, Policies</td></tr>
<tr><td data-label="Requirement">The store is not password protected</td><td data-label="Where to check it">Online Store, Preferences</td></tr>
<tr><td data-label="Requirement">Each product has a title, an image and a price above zero</td><td data-label="Where to check it">Products</td></tr>
<tr><td data-label="Requirement">The product is published and not Unlisted or hidden from search</td><td data-label="Where to check it">Product status and publishing</td></tr>
<tr><td data-label="Requirement">The category is allowed</td><td data-label="Where to check it">Shopify Catalog requirements</td></tr>
</tbody></table>
<p>Alcohol, tobacco and vaping, prescription and medical products, weapons and adult products are among the excluded categories. Products with no category are excluded too, so set one on every product. The full list is on Shopify's <a href="https://help.shopify.com/en/manual/shopify-catalog/requirements" rel="noopener">Catalog requirements page</a>.</p>

<h2 id="check">2. How do you check if you are already in?</h2>
<p><strong>Short answer:</strong> Open Sales channels, then Agentic, and look at the product count.</p>
<ol>
<li>In your Shopify admin, go to Sales channels, then Agentic.</li>
<li>Look at the Shopify Catalog section. It shows how many products are included.</li>
<li>If it says Ineligible, select it. Shopify shows the reason and what to do.</li>
<li>Open the ChatGPT channel settings and confirm what is turned on. Agentic checkout is on by default for eligible stores.</li>
</ol>
<p>If you do not want to take part, you can turn it off in the same place. Shopify says it can take up to 7 days for the data sharing to stop.</p>

<h2 id="cost">3. What does it cost, and who handles the order?</h2>
<p><strong>Short answer:</strong> Shopify lists no ChatGPT fee. You pay your normal payment processing fees, and the order arrives in your Shopify admin.</p>
<p>Some purchases can be completed by the assistant. Others open your own checkout inside ChatGPT or in a new tab, with your branding and payment methods. You still ship the order, answer the customer and handle returns. The details are on Shopify's <a href="https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/chatgpt" rel="noopener">Selling on ChatGPT page</a>.</p>

<h2 id="data">4. How do you write product data an assistant can use?</h2>
<p><strong>Short answer:</strong> Put the facts a careful shopper would ask for into the title, description and product fields.</p>
<p>People ask an assistant longer questions than they type into a search bar. For example: "a carry on backpack under $120 that fits a 16 inch laptop and handles rain". A product page that only says "The Voyager, made for dreamers" gives the assistant nothing to match.</p>
<table class="stack"><thead><tr><th>Field</th><th>Weak</th><th>Useful</th></tr></thead><tbody>
<tr><td data-label="Field"><strong>Title</strong></td><td data-label="Weak">The Voyager</td><td data-label="Useful">Voyager 28L Carry On Backpack, Water Resistant</td></tr>
<tr><td data-label="Field"><strong>Description</strong></td><td data-label="Weak">Made for dreamers</td><td data-label="Useful">Fits a 16 inch laptop. 48 x 30 x 18 cm. Weighs 1.1 kg.</td></tr>
<tr><td data-label="Field"><strong>Who it is for</strong></td><td data-label="Weak">Everyone</td><td data-label="Useful">Weekend trips and daily commuting</td></tr>
<tr><td data-label="Field"><strong>Limits</strong></td><td data-label="Weak">Not mentioned</td><td data-label="Useful">Handles light rain, not heavy rain</td></tr>
<tr><td data-label="Field"><strong>Variants</strong></td><td data-label="Weak">A new product for each color</td><td data-label="Useful">One product with color options</td></tr>
</tbody></table>
<p>That backpack is an example, not a real product. Three more points from Shopify's <a href="https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/products" rel="noopener">product guide for AI channels</a>:</p>
<ul>
<li><strong>Shipping:</strong> flat, price based and weight based rates can be shared. Rates calculated by a carrier or a third party app are not.</li>
<li><strong>Custom fields:</strong> if your real title or description sits in metafields, use the Channel mapping page to point Shopify to them.</li>
<li><strong>Legal wording:</strong> put any required disclosure in the first 6,000 characters of the description.</li>
</ul>

<h2 id="web">5. Why does your website still matter?</h2>
<p><strong>Short answer:</strong> ChatGPT also reads the open web, so your pages, reviews and guides can be used in an answer.</p>
<p>OpenAI uses a crawler called OAI-SearchBot for search. Its <a href="https://developers.openai.com/api/docs/bots" rel="noopener">documentation</a> says sites that block it will not be shown in ChatGPT search answers. It is separate from GPTBot, which collects content for training, so you can block one and allow the other. If you or a developer changed your robots.txt file, check it at yourstore.com/robots.txt.</p>
<p>Then add what a product feed cannot hold: a size guide, a comparison of your own models, honest answers to common questions, and real customer reviews. Our article on <a href="../seo-geo-aeo-explained/">SEO, GEO and AEO</a> explains how this fits with Google.</p>

<h2 id="myths">6. What should you ignore?</h2>
<ul>
<li><strong>Anyone who sells a guaranteed place in ChatGPT.</strong> Nobody outside OpenAI controls which products are shown.</li>
<li><strong>Stuffing descriptions with keywords.</strong> Facts help. Repeating "best backpack" ten times does not.</li>
<li><strong>Dropping your other channels.</strong> Treat this as one more place to be found. Keep working on search, email and repeat customers.</li>
</ul>

<h2 id="measure">7. How do you know if it is working?</h2>
<p>ChatGPT orders are shown as such in your Shopify admin. Also look at sessions with ChatGPT as the referrer. Then, once a month, ask ChatGPT five questions a real customer would ask and note whether you appear. Use a new chat each time, because answers change with the conversation. Expect small numbers at first.</p>

<h2 id="help">8. When should you get help?</h2>
<p>If you have hundreds of products with thin titles, missing categories or facts buried in images, cleaning them up is the real job, and it helps Google too. Our <a href="../../services/shopify-seo/">Shopify SEO service</a> covers product data, page content and structured data. <a href="../../contact.html">Send us your store link</a> and we will tell you what to fix first.</p>

<h2 id="faq">Common questions</h2>
<h3>Do I need an app to sell on ChatGPT with Shopify?</h3>
<p>No. Shopify says there is no separate ChatGPT sales channel to install. Eligible products are shared through Shopify Catalog.</p>
<h3>Can stores outside the United States sell on ChatGPT?</h3>
<p>Yes, if they sell to customers in the United States and meet the other rules. Shopify says the store itself can be based elsewhere.</p>
<h3>How much does it cost to sell on ChatGPT?</h3>
<p>Shopify lists no ChatGPT fee. Standard payment processing fees apply. Check Shopify's page for changes.</p>
<h3>Why are my products not showing in ChatGPT?</h3>
<p>First check that they are eligible in Sales channels, Agentic. If they are, the assistant may simply prefer other products for that question. Improve the title, facts, price clarity and reviews, then test again.</p>
<h3>Can I stop my products from appearing in ChatGPT?</h3>
<p>You can turn off Catalog access in the Agentic settings. Products may still appear through web crawling, so also review your robots.txt file if you want to stay out completely.</p>
"""
},
{
"slug": "shopify-products-not-showing-on-google",
"ctitle": "Shopify products not showing on Google: what to check",
"chi": ["not showing", "Google"],
"title": "Shopify Products Not Showing on Google? Check These Things in Order",
"cover": "GOOGLE", "hi": ["Not", "Google?"], "tag": "SEO",
"desc": "Shopify products not showing on Google? Find out if the page is blocked, not crawled, crawled but not indexed, or just ranking low, and fix the right one.",
"mins": 8, "date": "2026-12-28",
"body": """
<p>If your Shopify products are not showing on Google, first find out which problem you have. The page may be blocked, not found yet, read but left out, or already on Google and ranking too low to notice. Search for site:yourstore.com/products/your-product to start. Then use the URL Inspection tool in Google Search Console, which tells you the exact reason.</p>

<p>Each problem has a different fix, which is why general advice fails. In December 2026 a store owner <a href="https://community.shopify.com/t/how-can-i-fix-multiple-page-indexing-issues-in-google-search-console-for-my-shopify-store/715425?page=2" rel="noopener">asked the Shopify Community</a> about several indexing problems at once. The most useful reply made the same point: check each group separately, because some of them are not problems at all.</p>

<h2 id="which">1. Which problem do you have?</h2>
<p><strong>Short answer:</strong> Inspect one product address in Search Console and match the message to this table.</p>
<table class="stack"><thead><tr><th>What Google says</th><th>What it means</th><th>What to do</th></tr></thead><tbody>
<tr><td data-label="What Google says"><strong>URL is on Google</strong></td><td data-label="What it means">It is indexed but ranks low</td><td data-label="What to do">Improve the page and its links (section 6)</td></tr>
<tr><td data-label="What Google says"><strong>Excluded by noindex</strong></td><td data-label="What it means">The page tells Google to stay away</td><td data-label="What to do">Find what adds the tag (section 2)</td></tr>
<tr><td data-label="What Google says"><strong>Discovered, currently not indexed</strong></td><td data-label="What it means">Google knows the address but has not visited</td><td data-label="What to do">Add internal links, then wait (section 4)</td></tr>
<tr><td data-label="What Google says"><strong>Crawled, currently not indexed</strong></td><td data-label="What it means">Google read it and left it out</td><td data-label="What to do">Make the page more useful and less alike (section 5)</td></tr>
<tr><td data-label="What Google says"><strong>Alternate page with proper canonical tag</strong></td><td data-label="What it means">A copy that points to the main page</td><td data-label="What to do">Usually nothing. This is normal on Shopify</td></tr>
<tr><td data-label="What Google says"><strong>Not found (404)</strong></td><td data-label="What it means">The product was deleted or renamed</td><td data-label="What to do">Redirect it if there is a replacement</td></tr>
</tbody></table>
<p>The meanings come from Google's <a href="https://support.google.com/webmasters/answer/7440203" rel="noopener">page indexing help</a>. Google also says there that you should not expect every address on your site to be indexed. Aim for your important products and collections.</p>

<h2 id="blocked">2. Is something blocking the page?</h2>
<p><strong>Short answer:</strong> Check the store password, the product status and any hidden setting.</p>
<ul>
<li><strong>Password page.</strong> Google cannot read a store that is still in private mode. Check Online Store, then Preferences.</li>
<li><strong>Product status.</strong> A Draft or Archived product has no public page. An <a href="https://help.shopify.com/en/manual/products/product-status" rel="noopener">Unlisted product</a> can be bought through its link, but Shopify adds a noindex tag and removes it from your sitemap.</li>
<li><strong>Sales channel.</strong> The product must be published to Online Store.</li>
<li><strong>A hidden field.</strong> A metafield called <a href="https://help.shopify.com/en/manual/promoting-marketing/seo/hide-a-page-from-search-engines" rel="noopener">seo.hidden</a> set to 1 hides a page from search engines. Some apps set it for you.</li>
<li><strong>Theme code.</strong> A developer may have added a noindex tag while the store was being built and forgotten it.</li>
</ul>

<h2 id="sitemap">3. Did you give Google your sitemap?</h2>
<p><strong>Short answer:</strong> Shopify makes the sitemap for you. You only need to submit it once.</p>
<p>In Search Console, open Sitemaps, type sitemap.xml and submit. Shopify updates the file when you add products. If you sell in several countries on separate domains, <a href="https://help.shopify.com/en/manual/promoting-marketing/seo/find-site-map" rel="noopener">submit each one</a>. A sitemap helps Google find pages. It does not make Google keep them.</p>

<h2 id="discovered">4. What if Google has not visited the page yet?</h2>
<p><strong>Short answer:</strong> Link to it from pages Google already visits, then give it time.</p>
<p>Many products can only be reached by scrolling to page six of a collection. Add your important products to the homepage, to a small focused collection and to a related blog article. Then request indexing once. Google says crawling takes <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl" rel="noopener">a few days to a few weeks</a>, and that asking again for the same address does not make it faster.</p>

<h2 id="crawled">5. What if Google read the page and left it out?</h2>
<p><strong>Short answer:</strong> Give the page something that no other page has.</p>
<p>In a <a href="https://community.shopify.com/t/google-indexing-anomalies-some-pages-indexed-others-ignored-despite-clean-structure/687714" rel="noopener">September 2026 thread</a>, a merchant asked why Google kept some product pages and ignored others built the same way. The replies kept returning to two causes: pages too much like each other, and weak links from the rest of the store. Look for these:</p>
<ul>
<li><strong>Supplier text.</strong> If fifty other stores use the same description, Google has little reason to show yours. Rewrite your best sellers first.</li>
<li><strong>Near copies.</strong> Five products that differ only by color work better as one product with color options.</li>
<li><strong>Almost empty pages.</strong> One photo and one line is not enough. Add size, material, use, care, delivery and two or three real questions.</li>
</ul>
<p>Try it on ten products before you rewrite five hundred. Our <a href="../shopify-product-page-seo/">product page SEO checklist</a> shows what each page needs.</p>

<h2 id="low">6. What if the page is indexed but nobody sees it?</h2>
<p><strong>Short answer:</strong> Then you have a ranking problem, not an indexing problem.</p>
<p>In Search Console, open Performance, filter by the page and look at the searches and the average position. A position of 40 means you are on about the fourth page. New stores rarely rank for wide searches such as "leather wallet", but they can appear for exact ones such as "slim leather wallet with coin pocket". Use those words in the title, and build the collection page for the wider search. The <a href="../shopify-seo-guide/">Shopify SEO guide</a> covers the rest.</p>

<h2 id="shopping">7. Do you mean the Shopping results with photos and prices?</h2>
<p>Those come mainly from product data in Google Merchant Center, not only from your web pages. Connect the Google &amp; YouTube channel in Shopify and check that products are approved. If the account has a warning or a suspension, start with our guide to <a href="../google-merchant-center-suspended/">Merchant Center suspensions</a>.</p>

<h2 id="wait">8. How long should you wait?</h2>
<p>Google suggests <a href="https://support.google.com/webmasters/answer/7474347" rel="noopener">at least a week</a> after you submit a sitemap or request indexing before you assume there is a problem. Our advice is to fix one group of pages, wait two to four weeks, and compare. Changing everything each week only makes it harder to see what helped.</p>

<h2 id="help">9. When should you get help?</h2>
<p>Get help if important products stay out after you have fixed the content and links, or if your traffic dropped suddenly after a theme change or a move to Shopify. Our <a href="../../services/shopify-seo/">Shopify SEO service</a> starts with this diagnosis. You can also <a href="../../contact.html">send us your store link</a>. Nobody can promise that Google will index a page or rank it first.</p>

<h2 id="faq">Common questions</h2>
<h3>How long does it take for Shopify products to show on Google?</h3>
<p>Usually from a few days to a few weeks after Google can reach the page. New stores with few links often wait longer.</p>
<h3>Why does Google show my homepage but not my products?</h3>
<p>Your homepage has the most links, so Google visits it first. Link to your main products from the homepage and collections, and check that the products are active and published to Online Store.</p>
<h3>Is "Crawled, currently not indexed" a penalty?</h3>
<p>No. Google calls it common and says it does not always mean there is an issue. If it affects important products, improve the content and internal links.</p>
<h3>Should I request indexing for every product?</h3>
<p>No. Google limits how many addresses you can submit, and repeating a request does not help. Submit the sitemap, then request indexing for your few most important pages.</p>
<h3>Do I need an SEO app to get on Google?</h3>
<p>No. Shopify already creates the sitemap and canonical tags. An app can help you edit many pages at once, but it cannot make a thin page useful.</p>
"""
},
{
"slug": "shopify-orders-do-not-match-meta-ga4",
"ctitle": "Shopify orders do not match Meta or GA4: which number is right",
"chi": ["do not match"],
"title": "Shopify Orders Do Not Match Meta or GA4: Which Number Is Right?",
"cover": "DATA", "hi": ["Which", "Right?"], "tag": "Ads",
"desc": "Shopify orders not matching Meta or Google Analytics? See which number to trust, how big a gap is normal, and how to find a broken or double purchase event.",
"mins": 7, "date": "2026-12-28",
"body": """
<p>When Shopify orders do not match Meta or Google Analytics (GA4), trust Shopify for how many orders you received and how much you earned. Meta and GA4 do not count orders. They count the purchases they can see and give credit to a channel. A small steady gap is normal. A sudden change, or a gap in one direction that keeps growing, usually means tracking is broken.</p>

<p>Merchants ask this in many forms. One wrote in the Shopify Community, about paid traffic: <a href="https://community.shopify.com/t/shopify-sessions-are-woefully-less-than-google-ad-traffic-or-any-of-our-paid-sources-how-to-think-about-this-delta/615171" rel="noopener">"we don't know where to focus spend and improvements if the data is misleading"</a>. That is the real cost. If the number is wrong, you may switch off an ad that works or pay more for one that does not.</p>

<h2 id="count">1. What does each tool count?</h2>
<p><strong>Short answer:</strong> Each one answers a different question, so they were never meant to match.</p>
<table class="stack"><thead><tr><th>Tool</th><th>What it counts</th><th>Use it for</th></tr></thead><tbody>
<tr><td data-label="Tool"><strong>Shopify</strong></td><td data-label="What it counts">Every order placed</td><td data-label="Use it for">Revenue, refunds, stock and profit</td></tr>
<tr><td data-label="Tool"><strong>Meta Ads Manager</strong></td><td data-label="What it counts">Purchases Meta links to someone who saw or clicked an ad</td><td data-label="Use it for">Comparing one ad with another</td></tr>
<tr><td data-label="Tool"><strong>GA4</strong></td><td data-label="What it counts">Purchases seen in the browser when tracking was allowed</td><td data-label="Use it for">Comparing channels and pages</td></tr>
</tbody></table>
<p>For example, someone sees your ad on Monday, searches your name on Wednesday and buys. Shopify records one order. Meta can claim it, and GA4 can give it to Google search. All three are doing their job. Add Meta's and Google's sales together and you count that person twice.</p>

<h2 id="normal">2. How big a gap is normal?</h2>
<p><strong>Short answer:</strong> There is no official figure. Merchants commonly accept about 5% to 15%.</p>
<p>That range comes from store owners in a <a href="https://community.shopify.com/t/why-do-shopify-orders-and-meta-purchase-events-never-match-exactly/645132" rel="noopener">July 2026 thread</a>, where one also said 20% to 30% deserves a check. Treat it as experience, not a standard. Your own history is a better guide. Write down the gap every week, and act when it changes.</p>
<p>Compare the right numbers too. Shopify orders should be compared with all Purchase events in <strong>Events Manager</strong>. Ads Manager only shows the purchases credited to ads, so it should be lower than your total.</p>

<h2 id="low">3. Why does Meta or GA4 show fewer orders than Shopify?</h2>
<p><strong>Short answer:</strong> The tool could not see the order, or your tracking stopped working.</p>
<ul>
<li><strong>The shopper said no to tracking.</strong> Cookie choices, ad blockers and browser privacy settings all hide orders. Shopify lists these among the <a href="https://help.shopify.com/en/manual/reports-and-analytics/discrepancies" rel="noopener">reasons reports differ</a>.</li>
<li><strong>Your old checkout code stopped.</strong> On August 26, 2026, <a href="https://shopify.dev/docs/apps/build/online-store/blocking-script-tags" rel="noopener">script tags on the order status page</a> stopped for stores that are not on Shopify Plus. If your purchases fell in Meta or GA4 from about that date while Shopify orders stayed the same, this is the first thing to check. Tracking now belongs in an app pixel or under Settings, then Customer events.</li>
<li><strong>Only the browser is reporting.</strong> Meta can also receive orders directly from Shopify's server, through the Conversions API. Ad blockers cannot stop that. Since November 11, 2026, new connections <a href="https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing" rel="noopener">use both by default</a>, but Shopify says an older store that had chosen Standard sharing keeps its old setting.</li>
<li><strong>Orders that never touched the website.</strong> Draft orders, in person sales, subscription renewals and marketplace orders are in Shopify, but may not create a purchase event.</li>
</ul>

<h2 id="high">4. Why does Meta show more orders than Shopify?</h2>
<p><strong>Short answer:</strong> The same purchase is probably being sent twice.</p>
<p>This happens when an old pixel in the theme, a tracking app and the official Meta channel all send a Purchase. Meta can remove copies, but only when the browser and server versions carry <a href="https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events" rel="noopener">the same event name and event ID</a> and arrive within 48 hours. Two separate pixels do not share an ID, so both are counted.</p>
<p>Two smaller causes: Meta counts a sale on the day of the ad click or view and Shopify counts it on the day of the order, and Meta does not take away refunds in the way your Shopify reports do.</p>

<h2 id="test">5. How do you find the fault in 20 minutes?</h2>
<p><strong>Short answer:</strong> Place one order and watch where it appears.</p>
<ol>
<li><strong>Match the time zone.</strong> Shopify, the ad account and GA4 should use the same one. If they do not, compare whole weeks instead of single days.</li>
<li><strong>List every tracker.</strong> Check Settings, Customer events, then your apps, then the theme code. Write down each Meta pixel and each GA4 tag.</li>
<li><strong>Place one real order</strong> in a private window, and accept cookies.</li>
<li><strong>Count the Purchase events.</strong> In Meta Events Manager and in the GA4 Realtime report you want one purchase with the right value and currency.</li>
<li><strong>Read the result.</strong> None means the event is broken. Two means a duplicate. One with the wrong value means a setup error.</li>
<li><strong>Remove, do not add.</strong> Keep one official connection for each platform and take out the rest. Copy your theme before you edit code.</li>
</ol>
<p>Lost events are not filled in later, so write down the dates and do not judge ads on that period.</p>

<h2 id="decide">6. Which number should you use for decisions?</h2>
<p><strong>Short answer:</strong> Shopify for the business, Meta for choosing between ads, and one simple total to check both.</p>
<p>Divide total Shopify revenue by total ad spend for the week. Say you spent $500 on all ads and Shopify shows $2,000 in sales. The ratio is 4. Now you can watch one honest number. If Meta says results doubled and this ratio did not move, the extra sales are only on paper. The figures here are an example, not a target.</p>
<p>When you test ads, change one thing and compare ads with each other inside Meta. The tracking error is similar for all of them, so the ranking is still useful. Our <a href="../meta-ads-for-shopify-stores/">Meta ads guide</a> and <a href="../tiktok-ads-for-shopify/">TikTok ads guide</a> use the same method.</p>

<h2 id="help">7. When should you get help?</h2>
<p>Get help before you raise your budget if the test order shows none or two, if you cannot tell which app sends the event, or if numbers changed after August 26. Our <a href="../../services/meta-ads-for-shopify/">Meta, Google and TikTok ads service</a> starts with tracking for this reason. <a href="../../contact.html">Tell us what you see</a> and we will say where we would look first.</p>

<h2 id="faq">Common questions</h2>
<h3>Why do my Shopify orders not match Google Analytics?</h3>
<p>GA4 depends on the browser. Shoppers who refuse cookies or use blockers may not be counted, and time zones or an old checkout script can widen the gap. Shopify records the order either way.</p>
<h3>Is Shopify or Meta more accurate?</h3>
<p>Shopify is accurate for orders and revenue because it processes them. Meta is useful for comparing ads. It is not a sales ledger.</p>
<h3>Why does Meta show more purchases than Shopify?</h3>
<p>Usually because two pixels or apps send the same purchase. Place one test order and count the Purchase events in Events Manager.</p>
<h3>Did the August 2026 Shopify checkout change break my tracking?</h3>
<p>It may have, if you used custom scripts on the order status or thank you page and you are not on Shopify Plus. Compare the weeks before and after August 26 and place a test order.</p>
<h3>Can I make all the numbers match exactly?</h3>
<p>No. They measure different things. Aim for one clean purchase event per order and a gap that stays steady.</p>
"""
},
]
