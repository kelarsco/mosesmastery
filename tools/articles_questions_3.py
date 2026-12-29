"""Third set of community question articles (researched 29 and 30 December 2026). Same rules as articles_questions.py:
every figure links to its source, merchant quotes link to the thread, example numbers are labelled as examples, no client results, no promised outcomes."""


def _table(heads, rows):
    head = "".join(f"<th>{h}</th>" for h in heads)
    body = "".join("<tr>" + "".join(f'<td data-label="{h}">{"<strong>" + c + "</strong>" if i == 0 else c}</td>' for i, (h, c) in enumerate(zip(heads, r))) + "</tr>\n" for r in rows)
    return f'<table class="stack"><thead><tr>{head}</tr></thead><tbody>\n{body}</tbody></table>'


QUESTIONS_3 = [
{
"slug": "shopify-fees-and-profit-per-order",
"ctitle": "Shopify fees: what a $100 order really leaves you",
"chi": ["$100 order"],
"title": "Shopify Fees and Profit: What a $100 Order Really Leaves You",
"cover": "FEES", "hi": ["Every", "Cost"], "tag": "Finance",
"desc": "What does a $100 Shopify order leave after card fees, product cost, shipping, ads and apps? See the real rates, a worked example and how to find your break even ad return.",
"mins": 7, "date": "2026-12-30",
"body": f"""
<p>A $100 Shopify order rarely leaves $100 of profit, and it often leaves less than owners expect. Shopify's card fee is only one cost. Product cost, shipping you pay, ad spend, apps, your monthly plan and refunds all come out of the same $100. Work out what is left on one order, then work out the ad return you need to break even. Those two numbers tell you whether to scale or fix.</p>

<p>New owners say the surprise comes when everything is added together. A roundup of the most common complaints on r/shopify, written by <a href="https://painonsocial.com/blog/shopify-problems-reddit" rel="noopener">PainOnSocial</a>, puts the shock of seeing real profit margins after Shopify fees, payment processing and third party app costs near the top. It is a third party summary, not Shopify data, but it matches what we hear from stores.</p>

<h2 id="fees">1. What does Shopify charge on each order?</h2>
<p><strong>Short answer:</strong> A monthly plan plus a card fee on every online sale.</p>
<p>These are the US dollar rates listed on <a href="https://www.shopify.com/pricing" rel="noopener">Shopify's pricing page</a> when we checked in late December 2026. Pricing and payment options vary by country, so check yours before you copy any number.</p>
{_table(["Plan", "Monthly billing", "Online card rate", "Card fee on a $100 order", "Outside payment provider fee"], [
 ("Basic", "$39", "2.9% + 30¢", "$3.20", "2%"),
 ("Grow", "$105", "2.7% + 30¢", "$3.00", "1%"),
 ("Advanced", "$399", "2.5% + 30¢", "$2.80", "0.6%"),
])}
<p>The last column is a transaction fee Shopify adds when you use an outside payment provider. <a href="https://help.shopify.com/en/manual/payments/shopify-payments/shopify-payments-fees" rel="noopener">Shopify's fee page</a> says Shopify Payments, Shop Pay and Shop Pay Installments carry no such fee, and that PayPal is exempt with some exceptions. The provider's own processing fee is separate again.</p>

<h2 id="example">2. Where does a $100 order go?</h2>
<p><strong>Short answer:</strong> In this example, about $28 stays with the owner.</p>
<p>The numbers below are an example, not a benchmark. Swap in your own. We used the Basic plan and one order.</p>
{_table(["Cost on one $100 order", "Example", "Why it is there"], [
 ("Product cost", "$35", "What you paid the supplier or maker"),
 ("Shipping you pay", "$8", "The label cost beyond what the customer paid"),
 ("Card fee", "$3.20", "2.9% + 30¢ on Basic"),
 ("Ad cost for this order", "$22", "Ad spend divided by orders it brought"),
 ("Apps", "$2", "$60 a month shared over 30 orders"),
 ("Monthly plan", "$1.30", "$39 a month shared over 30 orders"),
 ("Left over", "$28.50", "Before refunds, returns and your time"),
])}
<p>Refunds and returns can take more. A refunded order has already cost you the ad and the shipping, and you may not get the card fee back. Do not forget it when you plan.</p>

<h2 id="check">3. How do you know how much ad return you need?</h2>
<p><strong>Short answer:</strong> Divide the price by what is left before ads.</p>
<p>In the example, before ads $50.50 is left from each $100 order (100 minus 35, 8, 3.20, 2 and 1.30). The ad return that breaks even is $100 divided by $50.50, which is about 2.0. At that return every ad dollar brings back two dollars of sales and nothing is left. Below it you lose money on each order you win from an ad.</p>
<p>Your number will differ. A store with a higher price or lower product cost needs a lower return. A store with free shipping on cheap items needs a higher one. Run the sum for your best selling product, not your average.</p>

<h2 id="levers">4. Which costs can you change?</h2>
<ul>
<li><strong>Price and bundles.</strong> A higher order value spreads the 30¢ and the shipping across more money.</li>
<li><strong>Shipping.</strong> Compare carrier rates and packaging weight before you promise free shipping.</li>
<li><strong>Apps.</strong> List every app and its monthly cost. Remove any you cannot connect to a sale.</li>
<li><strong>Returns.</strong> Clear sizing, photos and descriptions lower returns more than a stricter policy does.</li>
<li><strong>Plan.</strong> Moving to a higher plan lowers the card rate, but only pays off when your monthly card volume is large enough. Work out your own break even point with the table above.</li>
</ul>

<h2 id="faq">Questions store owners ask</h2>
<h3>Does Shopify take a cut of my sales on top of the card fee?</h3>
<p>Not on the plans above when you use Shopify Payments. The cost is the monthly plan and the card rate. Outside payment providers add a transaction fee, as the table shows.</p>
<h3>Do I pay the card fee on refunded orders?</h3>
<p>Check Shopify's current terms for your country. Treat it as a possible cost when you plan your margin.</p>
<h3>What margin is good enough to run ads?</h3>
<p>There is no single number. It depends on repeat purchases and how fast you need to grow. Start by knowing your break even return from the example above, then decide how much of a cushion you want.</p>
<h3>Should I upgrade my Shopify plan to lower fees?</h3>
<p>Only when the saving on card fees is larger than the extra monthly price. At low volume the cheaper plan is usually the better value.</p>
"""
},
{
"slug": "why-shoppers-leave-shopify-checkout",
"ctitle": "Why shoppers leave your Shopify checkout",
"chi": ["leave your Shopify checkout"],
"title": "Why Shoppers Leave Your Shopify Checkout (and What You Can Fix)",
"cover": "CHECKOUT", "hi": ["Checkout"], "tag": "CRO",
"desc": "Why do shoppers abandon a Shopify checkout? See the research on extra costs, forced accounts, trust and slow delivery, and the fixes a store owner can make today.",
"mins": 7, "date": "2026-12-30",
"body": f"""
<p>Shoppers leave a checkout mostly because the total costs more than they expected, because they were asked to create an account, or because they do not trust the store with their card. Some leave for reasons you cannot change, such as comparing prices. Others you can. Show the full cost early, allow guest checkout, offer familiar payment methods and make delivery and returns clear before the payment step.</p>

<h2 id="normal">1. Is losing most carts normal?</h2>
<p><strong>Short answer:</strong> Yes. About 7 in 10 carts are abandoned.</p>
<p>The <a href="https://baymard.com/blog/cart-abandonment-rate" rel="noopener">Baymard Institute</a> averages 50 studies published between 2006 and 2025 and arrives at 70.22%. The range across studies is 55% to 84%. Baymard also found that 42% of US online shoppers have abandoned a cart because they were just browsing or not ready to buy. Part of your loss is simply people thinking, and no checkout will recover them.</p>

<h2 id="reasons">2. Why do shoppers leave?</h2>
<p><strong>Short answer:</strong> Cost, delivery speed, trust and friction, in that order.</p>
<p>Baymard's list of reasons, after taking out the "just browsing" group, is below. People could give more than one answer, so the numbers do not add up to 100.</p>
{_table(["Reason shoppers gave", "Share", "What a store owner can do"], [
 ("Extra costs too high (shipping, tax, fees)", "40%", "Show shipping and tax early, and state any free shipping limit"),
 ("Delivery was too slow", "20%", "State the delivery time on the product page"),
 ("Did not trust the site with a card", "19%", "Clear policies, real contact details and familiar payment options"),
 ("The site wanted an account", "18%", "Offer guest checkout"),
 ("Checkout was too long or complicated", "17%", "Cut fields, keep one clear path"),
 ("The site had errors or crashed", "17%", "Test on a phone after every change"),
 ("Returns policy was not satisfactory", "13%", "Make the rule easy to find and fair"),
 ("Could not see the total up front", "12%", "Cart summary with every cost"),
 ("Card was declined", "10%", "Offer a second payment method"),
 ("Not enough payment methods", "9%", "Add the methods your buyers expect"),
])}
<p>All figures are from the <a href="https://baymard.com/blog/average-cart-abandonment-rate" rel="noopener">same Baymard research</a>. It is US focused, so treat it as a direction for your own checkout.</p>

<h2 id="fix">3. What can you change on Shopify?</h2>
<p><strong>Short answer:</strong> Everything on the table that is about cost, trust and clarity.</p>
<ul>
<li><strong>Tell people the cost before checkout.</strong> Put the delivery cost and time on the product page and in the cart. If you offer free shipping above a value, say so in the cart.</li>
<li><strong>Do not force accounts.</strong> In your checkout settings, look for the option that makes customer accounts optional. Wording in the admin changes, so search the settings for "accounts".</li>
<li><strong>Offer the payment methods your buyers expect.</strong> Wallets and cards at the least, plus any local methods in your market.</li>
<li><strong>Show you are a real business.</strong> A contact page, a business address or country and plain shipping and returns pages. Baymard notes that <a href="https://baymard.com/blog/footer-needs-return-shipping-links" rel="noopener">shoppers look for return and shipping links</a> in the footer before they buy.</li>
<li><strong>Keep the page fast and error free.</strong> Many extra apps at checkout means more places to break.</li>
</ul>
<p>Shopify standardises much of the checkout, so you will not change every part of it. What you control is the information around it and what the shopper sees before they get there.</p>

<h2 id="test">4. How do you test your own checkout?</h2>
<p><strong>Short answer:</strong> Buy from your own store on a phone.</p>
<ol>
<li>Use a mobile connection and a browser where you are not logged in as the owner.</li>
<li>Add a product, open the cart and write down every cost you can see.</li>
<li>Go to checkout and count the fields you must fill in.</li>
<li>Try a second country if you ship abroad, and a discount code.</li>
<li>Place one small real order and refund it afterwards.</li>
</ol>
<p>Ask someone who has never seen the store to do the same while you watch. Where they stop is where to start.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Is a 70% abandonment rate bad?</h3>
<p>It is the average across many studies, not a score. Compare your own number over time and fix the causes on the table above.</p>
<h3>Will abandoned cart emails solve it?</h3>
<p>They bring back some shoppers, but they do not fix the reasons people left. Do the fixes first, then the emails. See our <a href="../shopify-abandoned-cart-emails/">guide to a simple three email flow</a>.</p>
<h3>Why do I see abandoned checkouts that look fake?</h3>
<p>Bots can create them. Our guide on <a href="../shopify-fake-abandoned-checkouts/">fake abandoned checkouts</a> explains how to tell.</p>
<h3>Should I add more payment methods?</h3>
<p>Add the ones your buyers expect. Nine percent of shoppers in Baymard's research cited a lack of payment methods, so it matters, but it is not the biggest cause.</p>
"""
},
{
"slug": "shopify-no-sales-first-month",
"ctitle": "No sales in your first month on Shopify: a 30 day plan",
"chi": ["first month"],
"title": "No Sales in Your First Month on Shopify? A 30 Day Plan With No Ad Budget",
"cover": "FIRST", "hi": ["30", "Day", "Plan"], "tag": "Growth",
"desc": "No sales in your first month on Shopify? See why it is common, how to tell a traffic problem from a store problem, and a four week plan that uses no ad budget.",
"mins": 8, "date": "2026-12-30",
"body": f"""
<p>No sales in the first month is common, and it does not mean the store is broken. It usually means one of two things: too few people have seen it, or the people who did could not decide to buy. Find out which, then spend four weeks fixing the basics, asking real people to test the store, sharing it where your buyers already are, and giving first time buyers a reason to act. None of this guarantees a sale, but it removes the usual reasons for not getting one.</p>

<p>Store owners ask this every week in the Shopify Community. One reported <a href="https://community.shopify.com/t/no-sales-in-first-month/338593" rel="noopener">a little over 1000 sessions and still no sale</a> after a month, with ads and organic posts running. Another had <a href="https://community.shopify.com/t/i-m-not-getting-sales-on-my-shopify-store/328477" rel="noopener">traffic from Facebook ads after 20 days and no sales</a>. Replies in those threads repeat the same few ideas, and we have built the plan from them and from what we see in stores.</p>

<h2 id="which">1. Is it a traffic problem or a store problem?</h2>
<p><strong>Short answer:</strong> Look at visits first, then at what visitors do.</p>
<ul>
<li><strong>Almost no visits.</strong> Nobody knows the store exists. Spend your time on getting seen, not on redesigning.</li>
<li><strong>Visits, but few product views or add to carts.</strong> The first screen, the photos or the price put people off. Work on the product page.</li>
<li><strong>Add to carts, but no orders.</strong> Cost, trust or checkout friction. See <a href="../why-shoppers-leave-shopify-checkout/">why shoppers leave your checkout</a>.</li>
</ul>
<p>One reply in the 2 year thread suggests <a href="https://community.shopify.com/t/no-sales-in-my-store-sunce-i-started-akmost-2-years-ago/417339" rel="noopener">Google Analytics 4 to see traffic sources and drop off points</a>, and Hotjar for heatmaps and recordings. Set them up in week one, so you have data by week three.</p>

<h2 id="plan">2. What does the 30 day plan look like?</h2>
<p><strong>Short answer:</strong> Fix, test, share, then offer.</p>
{_table(["Week", "Goal", "What to do"], [
 ("1", "Fix the basics", "Remove placeholder text, check every menu link, add a contact page, make photos clear and the add to cart button easy to see. Set up analytics."),
 ("2", "Get honest eyes on it", "Ask 5 to 10 people who fit your buyer to try buying, while you watch. Fix what slows them."),
 ("3", "Get seen for free", "Share short real videos of the product in use, join conversations where your buyers already are, and collect emails."),
 ("4", "Give a reason to buy now", "A small first order offer, such as free shipping or a modest discount. Read your analytics and change one thing at a time."),
])}
<p>The week 1 list comes from a <a href="https://community.shopify.com/t/why-am-i-not-making-any-sales-on-my-online-store/165160/1" rel="noopener">community reply</a> that stresses working menu links, no placeholder text and a clear contact page. The week 2 idea of getting <a href="https://community.shopify.com/t/i-m-not-getting-sales-on-my-shopify-store/328477" rel="noopener">5 to 10 users to review and test</a> the site comes from another reply. Week 3 and 4 follow a member's post on <a href="https://community.shopify.com/t/3-simple-to-get-your-first-sale-as-a-new-shopify-store-owner/573602" rel="noopener">getting a first sale</a>: clear images, short authentic videos on TikTok or Instagram, and a small perk for first time buyers.</p>

<h2 id="free">3. Where can the first visitors come from for free?</h2>
<p><strong>Short answer:</strong> From places where your buyers already are, with something useful for them.</p>
<ul>
<li><strong>Short videos.</strong> Show the product being used, with real hands and real light. Post the same idea several ways, and keep what gets watched.</li>
<li><strong>Communities you belong to.</strong> Answer questions without a link first. Follow each group's rules on promotion.</li>
<li><strong>People you know who fit.</strong> Ask them to look at the store and tell you honestly what confuses them. Do not ask them to buy to be kind.</li>
<li><strong>An email list.</strong> A simple sign up with a reason to join, so visitors who are not ready to buy can come back.</li>
</ul>

<h2 id="avoid">4. What should you avoid?</h2>
<ul>
<li><strong>Anyone who contacts you claiming to be from Shopify.</strong> In the <a href="https://community.shopify.com/t/heavy-traffic-but-no-sales/561133" rel="noopener">heavy traffic thread</a>, a reply warns that some people claim to be from the Shopify Fraud Team and try to scare store owners into engaging. Do not share logins with them.</li>
<li><strong>Bought traffic and followers.</strong> They skew your data and almost never buy.</li>
<li><strong>Changing many things at once.</strong> You will not know what worked.</li>
<li><strong>Waiting for perfect.</strong> The same post on first sales says perfection is not required, and that consistency and patience matter more.</li>
</ul>

<h2 id="faq">Questions store owners ask</h2>
<h3>How long should I wait before I change my store?</h3>
<p>Fix the clear problems straight away, such as missing contact details or broken links. For design changes, wait until you have a few weeks of data so you change what the data points to.</p>
<h3>Should I start with paid ads?</h3>
<p>Only when the store converts the visitors it already gets. Ads send more people to the same page. If the page does not convince them, ad money is lost faster.</p>
<h3>Is dropshipping the reason I have no sales?</h3>
<p>Not by itself. A reply in one thread noted the store looked like it ran on a <a href="https://community.shopify.com/t/i-m-not-getting-sales-on-my-shopify-store/328477" rel="noopener">drop shipping model</a> with a basic design. What matters is clear photos, honest delivery times and a page that answers a buyer's doubts.</p>
<h3>Can you guarantee my first sale?</h3>
<p>No. Nobody honestly can. We can review the store and tell you what we would fix first. Start with our <a href="../shopify-traffic-but-no-sales/">guide on traffic but no sales</a>.</p>
"""
},
{
"slug": "shopify-return-policy-that-builds-trust",
"ctitle": "Shopify return policy that builds trust",
"chi": ["return policy"],
"title": "Shopify Return Policy: What to Include So Buyers Trust You",
"cover": "RETURNS", "hi": ["Trust"], "tag": "Trust",
"desc": "What should a Shopify return policy say? See what buyers check, the parts every policy needs, plain wording you can adapt, where to place it and what the law may add.",
"mins": 7, "date": "2026-12-30",
"body": f"""
<p>A good Shopify return policy answers the questions a nervous buyer has before they pay: how long they have, what can be returned, who pays for postage, how they get their money back, and who to ask. Write it in plain words, put it where shoppers can find it before checkout, and make sure it matches what you will really do. A clear policy does not cause returns. It removes a reason not to buy.</p>

<h2 id="why">1. Do buyers really read return policies?</h2>
<p><strong>Short answer:</strong> Many do, before the first purchase.</p>
<p>Shopify's guide quotes the National Retail Federation's 2025 Retail Returns Landscape report: <a href="https://www.shopify.com/ae/blog/ecommerce-return-policy" rel="noopener">81% of shoppers read return policies before buying from a retailer for the first time</a>, and 71% say a poor returns experience makes them less likely to shop there again. In Baymard's research on why people leave checkout, <a href="https://baymard.com/blog/average-cart-abandonment-rate" rel="noopener">13% said the returns policy was not satisfactory</a>. These are surveys, not a promise that a policy will raise your sales, but they show where doubt sits.</p>

<h2 id="include">2. What should the policy include?</h2>
<p><strong>Short answer:</strong> The seven items Shopify lists, in words a stranger understands.</p>
<p>Shopify's <a href="https://www.shopify.com/blog/return-policy-examples" rel="noopener">return policy examples</a> list the core parts. Here they are with the question each one answers.</p>
{_table(["Part", "The buyer's question", "Write it like this"], [
 ("Return window", "How long do I have?", "State the number of days and when they start, for example from delivery"),
 ("Eligibility", "What can I send back?", "Condition, packaging, and what is excluded, such as worn or personalised items"),
 ("Refund type", "What do I get?", "Money back to the card, store credit or exchange, and when"),
 ("Return shipping", "Who pays postage?", "Say who pays, and whether you give a label"),
 ("Restocking fees", "Will anything be deducted?", "Say none, or state the fee clearly"),
 ("Process and timeline", "What do I do and how long does it take?", "Numbered steps and a refund time after you receive the item"),
 ("Contact", "Who do I ask?", "An email on your own domain and when you reply"),
])}
<p>If you ship internationally, add who pays duties and return postage, as the same guide points out for international returns.</p>

<h2 id="write">3. What does clear wording look like?</h2>
<p><strong>Short answer:</strong> Short sentences, numbers instead of "reasonable", and no surprises.</p>
<p>Adapt this to your real rules. It is a starting point, not legal advice.</p>
<blockquote><p>You can return unused items in their original packaging within [30] days of delivery. Email [hello@yourstore.com] with your order number and we will send return instructions within [2 business days]. [We pay / You pay] return postage. When we receive the item we refund the original payment method within [5 business days]. Final sale items and [personalised products] cannot be returned unless they arrive damaged.</p></blockquote>
<p>Only keep a number if you will honour it. Replace every bracket and delete what does not apply.</p>

<h2 id="where">4. Where should the policy appear?</h2>
<p><strong>Short answer:</strong> Everywhere the doubt appears.</p>
<ul>
<li><strong>Footer.</strong> Baymard notes that many users look for <a href="https://baymard.com/blog/footer-needs-return-shipping-links" rel="noopener">return and shipping links in the footer</a>.</li>
<li><strong>Product page.</strong> One line next to the buy button, such as "30 day returns", with a link to the full policy.</li>
<li><strong>Cart.</strong> A short reminder before the payment step.</li>
<li><strong>Its own page.</strong> Keep shipping and returns on separate pages so each answer is easy to find.</li>
</ul>

<h2 id="law">5. What does the law and Shopify add?</h2>
<p><strong>Short answer:</strong> Your policy cannot take away rights the law gives buyers.</p>
<p>Shopify's guide notes that a <a href="https://www.shopify.com/id/blog/return-policy" rel="noopener">store cannot use its return policy to remove rights granted by law</a>, and that enforceability depends on the consumer laws that apply, how the terms were presented before purchase and whether the policy conflicts with them. Rules differ between countries, so check the rules for the places you sell to or ask a lawyer.</p>
<p>Shopify offers a free return policy generator as a starting point and says to edit it to match your actual rules. Shopify's guide also lists <a href="https://www.shopify.com/ph/blog/ecommerce-return-policy" rel="noopener">turning on self serve returns</a> in the admin. Shopify <a href="https://www.shopify.com.au/blog/return-policy" rel="noopener">says</a> store created return labels are available when the store's primary location and the customer's address are both in the US, so confirm what applies to you.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Will a generous policy increase returns?</h3>
<p><a href="https://www.shopify.in/retail/retail-returns-exchanges" rel="noopener">Shopify's own guide</a> says most buyers return an item because the purchase did not work out, not because returning is easy. Clear sizing, photos and descriptions reduce returns more than strict rules do.</p>
<h3>Should I offer free returns?</h3>
<p>Only if your margin allows. Work out your costs with our guide on <a href="../shopify-fees-and-profit-per-order/">fees and profit per order</a>, then decide. A fair rule stated clearly can work better than a promise you cannot afford.</p>
<h3>Can I say no returns?</h3>
<p>You can for some products, such as personalised or hygiene items, if you state it clearly before purchase and the law in your market allows. Expect some buyers to hesitate.</p>
<h3>Do I need a lawyer for this?</h3>
<p>For a small store the generator and your own honest rules are a reasonable start. If you sell in several countries or high value items, get legal advice.</p>
"""
},
{
"slug": "shopify-store-feedback-from-the-community",
"ctitle": "How to get useful feedback on your Shopify store",
"chi": ["feedback"],
"title": "How to Get Useful Feedback on Your Shopify Store From the Community",
"cover": "FEEDBACK", "hi": ["Community"], "tag": "Growth",
"desc": "Asking the Shopify Community to review your store? See what to include in your post, which advice to act on, how to spot sales pitches and scams, and how to test with real buyers.",
"mins": 7, "date": "2026-12-30",
"body": f"""
<p>To get useful feedback on a Shopify store, post the store link, say how long it has been live, say where visitors come from and how many, say what you have already tried, and ask one clear question. Then sort the replies. Act on advice you can check, treat replies that end in a sales pitch with care, and never share a password with anyone. Feedback from people who fit your buyer is worth more than feedback from other sellers.</p>

<h2 id="post">1. What should your post include?</h2>
<p><strong>Short answer:</strong> Everything a stranger needs to help without asking again.</p>
<p>Look at how threads go. In <a href="https://community.shopify.com/t/heavy-traffic-but-no-sales/561133" rel="noopener">one thread</a> the first reply asked for the store URL, and in <a href="https://community.shopify.com/t/why-is-my-new-online-store-not-getting-traffic-or-sales/190499" rel="noopener">another</a> the first reply was "Can you drop your store URL?" Posts without the link get generic answers. A better post has six parts:</p>
<ul>
<li><strong>The link,</strong> to the live store and not a password protected page.</li>
<li><strong>How long it has been live,</strong> and whether you have changed anything lately.</li>
<li><strong>Visits and where they come from,</strong> with the numbers if you have them.</li>
<li><strong>What you sell and to whom,</strong> in one sentence.</li>
<li><strong>What you already tried,</strong> so people do not repeat it.</li>
<li><strong>One question,</strong> such as "Why do visitors leave after the product page?"</li>
</ul>
<p>The owner in the <a href="https://community.shopify.com/t/no-sales-in-first-month/338593" rel="noopener">first month thread</a> did most of this well: a month live, a little over 1000 sessions, ads and organic posts, Search Console set up, and the link.</p>

<h2 id="replies">2. What do replies usually say?</h2>
<p><strong>Short answer:</strong> The same few things, and you can check most of them.</p>
{_table(["Advice you will see", "Seen in", "How to check it"], [
 ("Fix trust signals: working links, no placeholder text, a clear contact page", "<a href=\"https://community.shopify.com/t/why-am-i-not-making-any-sales-on-my-online-store/165160/1\" rel=\"noopener\">Community thread</a>", "Click every link on a phone and read every page"),
 ("Have 5 to 10 people test the site", "<a href=\"https://community.shopify.com/t/i-m-not-getting-sales-on-my-shopify-store/328477\" rel=\"noopener\">Community thread</a>", "Watch them try to buy and note where they stop"),
 ("Use Google Analytics 4 and Hotjar", "<a href=\"https://community.shopify.com/t/no-sales-in-my-store-sunce-i-started-akmost-2-years-ago/417339\" rel=\"noopener\">Community thread</a>", "Install them, wait a week, read the drop off"),
 ("Offer free shipping or a first order discount", "<a href=\"https://community.shopify.com/t/why-am-i-not-making-any-sales-on-my-online-store/165160/1\" rel=\"noopener\">Community thread</a>", "Test one offer for two weeks and compare"),
 ("Email marketing", "<a href=\"https://community.shopify.com/t/no-sales-in-first-month/338593\" rel=\"noopener\">Community thread</a>", "Add a sign up and see whether people join"),
])}
<p>Advice like "buy a better theme" is harder to check. Ask what exactly is wrong with the current page. Good advice names the page, the problem and the reason.</p>

<h2 id="pitches">3. How do you spot a pitch or a scam?</h2>
<p><strong>Short answer:</strong> Look at what the reply asks you to do next.</p>
<ul>
<li><strong>A reply that mostly describes the replier's own services.</strong> Some replies in these threads open with tips and then promote the writer's agency. The tips can still be fine. Judge them on their own and ask for the specific problem, not a call.</li>
<li><strong>Anyone claiming to be from Shopify.</strong> A reply in the <a href="https://community.shopify.com/t/heavy-traffic-but-no-sales/561133" rel="noopener">heavy traffic thread</a> warns about people who claim to be from the Shopify Fraud Team and scare owners into engaging. Do not click their links or share logins.</li>
<li><strong>A request for your password, a login code or payment.</strong> Nobody needs these to give feedback. If someone needs access to help later, use a collaborator request so your login stays yours.</li>
</ul>

<h2 id="testers">4. How do you get feedback from real buyers?</h2>
<p><strong>Short answer:</strong> Ask people who could buy from you, and watch instead of asking.</p>
<ol>
<li>Find 5 to 10 people who fit your buyer. Friends of friends work better than close friends.</li>
<li>Give each a task: "Find a gift under $50 and get to checkout." Do not explain the store.</li>
<li>Watch them on a phone, or ask them to share their screen. Note where they stop or frown.</li>
<li>Ask three questions afterwards: What would stop you from buying? What did you not understand? What did you expect to see and did not?</li>
<li>Fix the thing that two or more of them hit first.</li>
</ol>
<p>Seven people who struggle in the same place tell you more than fifty replies that say "looks nice".</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Is it safe to post my store link in the community?</h3>
<p>Yes. It is a public store. Never post admin links, passwords or customer details.</p>
<h3>Should I pay for a store review?</h3>
<p>Only if the person shows you what they will check and what you get at the end. Our <a href="../shopify-cro-audit-cost/">CRO audit cost guide</a> explains what a fair review includes.</p>
<h3>How many pieces of feedback should I act on?</h3>
<p>Act on the ones that repeat. One person's taste is an opinion. Three people stopping at the same place is a finding.</p>
<h3>Can you review my store?</h3>
<p>Yes. Our <a href="../../audit.html">free store scan</a> checks the basics with no signup, and a person can review the rest if you want one.</p>
"""
},
]
