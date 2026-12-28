"""Second set of community question articles (researched 28 December 2026). Same rules as articles_questions.py:
every figure links to its source, merchant quotes link to the thread, no client results, no promised outcomes."""


def _table(heads, rows):
    head = "".join(f"<th>{h}</th>" for h in heads)
    body = "".join("<tr>" + "".join(f'<td data-label="{h}">{"<strong>" + c + "</strong>" if i == 0 else c}</td>' for i, (h, c) in enumerate(zip(heads, r))) + "</tr>\n" for r in rows)
    return f'<table class="stack"><thead><tr>{head}</tr></thead><tbody>\n{body}</tbody></table>'


QUESTIONS_2 = [
{
"slug": "shopify-payouts-on-hold",
"ctitle": "Shopify payouts on hold: what to do first",
"chi": ["payouts", "on hold"],
"title": "Shopify Payouts on Hold? What It Means and What to Do First",
"cover": "PAYOUTS", "hi": ["On", "Hold"], "tag": "Payments",
"desc": "Shopify payouts on hold? See the common reasons, where Shopify tells you what it needs, how to answer the review, and how to keep your store running.",
"mins": 7, "date": "2026-12-28", "nomid": True,
"body": f"""
<p>When Shopify payouts are on hold, Shopify Payments has stopped sending you money while it checks something. The cause is usually missing information, a bank detail, disputes, or a fast change in sales. Look for the reason in three places first: the banner in your admin, the store owner's email inbox, and your payout page. Answer that exact request, then plan your cash as if the money will arrive late.</p>

<p>Merchants asked about this all year. One wrote in June 2026 that their payouts had been <a href="https://community.shopify.com/t/shopify-payouts-held-for-4-weeks-with-no-clear-resolution/643902" rel="noopener">held for four weeks with no clear answer</a>. Another reported in October that their identity check was approved in August, yet <a href="https://community.shopify.com/t/payouts-frozen-for-over-2-months-despite-id-verification-how-to-reach-the-risk-team/705355" rel="noopener">the payouts were still frozen</a>. Neither thread shows a trick that released the money, so be careful with anyone who sells one.</p>

<h2 id="really">1. Is it really a hold?</h2>
<p><strong>Short answer:</strong> Check the payout status. Several normal delays look like a hold.</p>
<p>In your Shopify admin, open Finance, then Payouts, and compare what you see with this table. The timings come from Shopify's <a href="https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payout-timing" rel="noopener">payout timing page</a>.</p>
{_table(["What you see", "What it means", "What to do"], [
 ("Money not in the bank yet", "Banks usually need 1 to 3 more days after a payout", "Wait three business days, then ask the bank"),
 ("You just changed bank account", "Payouts pause for 4 calendar days", "Wait. Do not change it again"),
 ("Failed payout", "Often wrong bank details or the wrong currency", "Correct the details"),
 ("Negative balance", "Refunds, disputes or fees are higher than your sales", "New sales fill it first"),
 ("Reserve", "Part of your money is kept back to cover disputes", "Read the terms in the email"),
 ("Held or account review", "Shopify is checking the account", "Follow the steps below"),
])}

<h2 id="why">2. Why does Shopify hold payouts?</h2>
<p><strong>Short answer:</strong> It is protecting itself from refunds and disputes that you might not be able to cover.</p>
<p>Shopify's <a href="https://help.shopify.com/en/manual/payments/shopify-payments/payouts/account-holds" rel="noopener">page on account holds</a> and its <a href="https://help.shopify.com/en/manual/payments/shopify-payments/payouts/risk-evaluation-process" rel="noopener">risk page</a> name these reasons:</p>
<ul>
<li><strong>Missing or mismatched details.</strong> The business name, owner, address or tax details do not agree with each other.</li>
<li><strong>A product or business type that is not supported.</strong> Some goods need extra review, such as gold, watches and fine jewelry.</li>
<li><strong>Disputes and refunds.</strong> Shopify says it holds stores to a stricter standard than the Visa and Mastercard limits.</li>
<li><strong>A sudden jump in sales.</strong> A viral week looks the same as a risky one until you explain it.</li>
<li><strong>Slow delivery.</strong> Orders that arrive later than your store promised lead to disputes.</li>
<li><strong>A legal notice.</strong> If a creditor sends one, Shopify cannot remove it. The creditor has to release it first.</li>
</ul>

<h2 id="first">3. What should you do in the first 24 hours?</h2>
<p><strong>Short answer:</strong> Find the exact request, answer it once with everything, and stop changing the account.</p>
<ol>
<li><strong>Log in as the store owner.</strong> Shopify says only the owner can see the details and clear a hold. Staff may see nothing.</li>
<li><strong>Search the owner's inbox and spam folder.</strong> The request goes to that address, which is often an old one.</li>
<li><strong>Check that the email is real.</strong> Do not click a link that asks for bank details. Open your admin yourself and look for the same message there.</li>
<li><strong>Send one complete reply.</strong> Reply in the same email conversation. Clear scans, whole pages, and names that match your account.</li>
<li><strong>Leave the account alone.</strong> A new bank account or owner during a review gives them one more thing to check.</li>
<li><strong>Ship every open order.</strong> Late orders turn into disputes, and disputes make the hold harder to clear.</li>
</ol>

<h2 id="explain">4. What should your reply include?</h2>
<p><strong>Short answer:</strong> One page that shows you are real, you have the goods, and customers get their orders.</p>
<p>In a <a href="https://community.shopify.com/t/shopify-payments-disabled-120-day-payout-hold-only-10-chargebacks-on-2-500-orders-0-4/583187" rel="noopener">2026 thread about a 120 day hold</a>, another merchant suggested a one page summary. We think that is sensible, because a reviewer can read it quickly. If nobody has asked for documents, send it to your open support case. Include:</p>
<ul>
<li>What you sell, where the stock comes from, and who ships it.</li>
<li>Supplier invoices for the products that sold most.</li>
<li>Total orders, how many are delivered, and how many are still open.</li>
<li>Tracking numbers for a sample of recent orders.</li>
<li>Each dispute, its reason, and what you changed after it.</li>
<li>The cause of any sales jump, such as an ad, a creator or a holiday.</li>
</ul>
<p>Be honest about problems. If deliveries were late in November, say so and show what is different now.</p>

<h2 id="cash">5. How do you keep the store running?</h2>
<p><strong>Short answer:</strong> Work out how many days of costs you can pay, then cut spending to fit.</p>
<p>Here is a simple example with made up numbers. You have $4,000 in the bank. Stock and shipping cost you $150 a day, ads cost $100 and apps cost $10. That is $260 a day, so you can last about 15 days. Pause the ads and it becomes 25 days. Then:</p>
<ul>
<li><strong>Slow the ads before you slow the shipping.</strong> New orders you cannot ship create the disputes you are trying to avoid.</li>
<li><strong>Add a second payment method.</strong> PayPal or another provider pays out separately. Check its rules and fees first.</li>
<li><strong>Ask suppliers for a few more days.</strong> Most prefer an early call to a late payment.</li>
<li><strong>Do not hide the problem from customers with late orders.</strong> A short, honest update prevents many disputes.</li>
</ul>

<h2 id="long">6. How long does a hold last?</h2>
<p><strong>Short answer:</strong> Shopify gives no fixed time. Threads describe anything from days to about four months.</p>
<p>Shopify's help pages do say that higher risk accounts can be moved to a payout schedule of 5 to 20 business days, and that support cannot shorten it on request. If you hear nothing, write once a week in the same case with the case number and one clear question: "Is there anything you still need from me?" Opening ten new chats usually starts ten new conversations. If a large amount is held for a long time, speak to a lawyer or accountant where your business is registered.</p>

<h2 id="avoid">7. How do you make another hold less likely?</h2>
<ul>
<li>Keep the legal name, address and bank account the same everywhere.</li>
<li>Show honest delivery times, and send tracking for every order.</li>
<li>Reply to customers within a day. Many disputes begin as an unanswered email.</li>
<li>Answer every dispute on time. Our guide to <a href="../shopify-chargeback-item-not-received/">item not received chargebacks</a> shows how.</li>
<li>Stop <a href="../shopify-fake-abandoned-checkouts/">card testing bots</a> early, because they bring declined payments and fraud disputes.</li>
<li>Keep enough cash for two to four weeks of costs outside Shopify.</li>
</ul>

<h2 id="help">8. When should you get help?</h2>
<p>No agency can release your payouts, including us, so do not pay anyone who says they can. We can help with the parts of a store that lead to disputes: unclear delivery times, thin policies, weak product pages and missing contact details. Start with our <a href="../../audit.html">free store audit</a> or <a href="../../contact.html">send us your store link</a>.</p>

<h2 id="faq">Common questions</h2>
<h3>Can I still take orders while my payouts are on hold?</h3>
<p>Usually yes. Shopify says customers can normally still check out, but you are not paid for those orders until the hold is cleared. In some cases a store cannot take new orders.</p>
<h3>Will Shopify return my money?</h3>
<p>A hold or reserve delays the money. It can also be used to cover refunds and disputes, so the final amount may be lower. Read the terms in your email.</p>
<h3>Why are my first Shopify payouts slow?</h3>
<p>New accounts can be held while details are checked. After that, normal settlement is about 3 business days in the US, UK, Canada and most of Europe, plus bank time.</p>
<h3>Can I call the team that reviews my account?</h3>
<p>Merchants report that normal support cannot see or speed up that review. Use the email conversation or case you already have.</p>
<h3>Should I open a new Shopify store to get around a hold?</h3>
<p>No. Shopify looks at other businesses you have run, so a second store can make things worse.</p>
"""
},
{
"slug": "shopify-chargeback-item-not-received",
"ctitle": "Item not received chargeback on Shopify: how to answer it",
"chi": ["Item not received"],
"title": "Item Not Received Chargeback on Shopify: How to Answer It When Tracking Says Delivered",
"cover": "DISPUTE", "hi": ["Not", "Received"], "tag": "Payments",
"desc": "Customer says the item was not received but tracking says delivered? See what evidence to send, when to refund, what Shopify Protect covers and how to prevent it.",
"mins": 7, "date": "2026-12-28", "nomid": True,
"body": f"""
<p>To answer an "item not received" chargeback on Shopify, prove that the order reached the right address before the dispute was opened. Send the carrier's delivery confirmation, the address the customer typed at checkout, the dates, and any message where the customer talks about the parcel. You usually have 7 to 21 days. The bank decides, not Shopify, and its decision is final.</p>

<p>This is one of the most frustrating disputes, because it can be lost even when tracking says delivered. In a <a href="https://community.shopify.com/t/charge-back-on-an-item-successfully-delivered-with-tracking-evidence/347448" rel="noopener">community thread</a> that ran from 2024 to October 2026, a small merchant lost $131.44 plus a $15 fee on a delivered order. They had refunded one missing item and shipped the other two. We cannot promise you will win, but a clear answer gives the bank less room to guess.</p>

<h2 id="inquiry">1. Is it a chargeback or an inquiry?</h2>
<p><strong>Short answer:</strong> With an inquiry you still have the money. With a chargeback it has already been taken.</p>
{_table(["", "Inquiry", "Chargeback"], [
 ("Your money", "Not taken yet", "Order amount and fee are taken at once"),
 ("Best move", "Contact the customer today and solve it", "Contact the customer, and prepare evidence"),
 ("Time to respond", "Shown in your admin", "Usually 7 to 21 days"),
 ("Time to a decision", "Often 65 to 75 days", "Up to 75 days"),
 ("If you lose", "It may become a chargeback", "You lose the amount and the fee"),
])}
<p>These times and the fees below come from Shopify's <a href="https://help.shopify.com/en/manual/payments/chargebacks/chargeback-process" rel="noopener">chargeback guide</a>. The fee is $15 in the United States, £10 in the United Kingdom and €15 in most EU countries. You get it back if you win.</p>

<h2 id="talk">2. Should you contact the customer first?</h2>
<p><strong>Short answer:</strong> Yes, always, and in writing.</p>
<p>Many of these are not fraud. The parcel is with a neighbor, or the customer did not recognize the shop name. Send a short, friendly message with the tracking link and the delivery date. If they find the parcel, ask them to contact their bank and withdraw the dispute, and save that reply as evidence. Do not refund a chargeback separately while it is open, because you could end up paying twice.</p>

<h2 id="evidence">3. What evidence should you send?</h2>
<p><strong>Short answer:</strong> Lead with proof of delivery to the correct address. Everything else supports it.</p>
<p><a href="https://usa.review.visa.com/supporting-info/merchandise-services-not-received-condition-13-1.html" rel="noopener">Visa's guidance</a> asks for proof that the cardholder, or someone they authorized, received the goods. It gives the example of a carrier confirming delivery to the correct address. Send these in this order:</p>
<ol>
<li><strong>Delivery confirmation from the carrier.</strong> Date, time, city, and a signature or photo if there is one. A tracking number alone is weaker than a screenshot of the page.</li>
<li><strong>The address match.</strong> Show the address typed at checkout next to the address on the label.</li>
<li><strong>The dates.</strong> Ordered, shipped, delivered, dispute opened. Delivery must come before the dispute.</li>
<li><strong>Messages.</strong> Any reply where the customer mentions the product, the size or a return. Asking to swap a size means they have it.</li>
<li><strong>Your delivery promise.</strong> The delivery time shown on the product page or at checkout.</li>
</ol>
<p>Label each file so a stranger understands it in seconds, for example "Carrier page, delivered 4 December, 2:14 pm". Shopify Payments adds basic order data for you and sends the response on the due date even if you add nothing. Do not rely on that. Add your own proof early.</p>

<h2 id="write">4. What should the written answer say?</h2>
<p><strong>Short answer:</strong> Four or five plain sentences. Facts and dates, no anger.</p>
<p>You can adapt this example:</p>
<blockquote><p>The customer ordered on 28 November and gave the address shown in file 1. We shipped on 29 November with the tracking number in file 2. The carrier confirmed delivery to that address on 4 December at 2:14 pm, shown in file 3. The dispute was opened on 11 December, seven days after delivery. We emailed the customer on 12 December and have had no reply.</p></blockquote>
<p>If you sent the order in two parcels or refunded one item, explain it in the first line. The merchant in the thread above had exactly that kind of order, and a reviewer who sees two amounts may not understand why.</p>

<h2 id="fight">5. Fight it or accept it?</h2>
<p><strong>Short answer:</strong> Fight when you have delivery proof to the right address. Accept when you do not.</p>
{_table(["Your situation", "What we would do"], [
 ("Delivered, address matches, customer replied", "Fight it. This is your strongest case"),
 ("Delivered, address matches, no reply", "Fight it, and send every date"),
 ("Delivered, but to a different address", "Check for a typing mistake or a change request first"),
 ("Tracking stopped before delivery", "Refund or accept it, then claim from the carrier"),
 ("No tracking", "Accept it, and use tracking next time"),
])}
<p>Losing costs the sale, the product, the shipping and the fee. On a $60 order in the US that is $75 taken from your account, before the cost of the goods. If a customer complains <em>before</em> they go to the bank and tracking has clearly stopped, an early refund saves the fee and keeps a dispute off your record.</p>

<h2 id="protect">6. Does Shopify Protect cover this?</h2>
<p><strong>Short answer:</strong> Do not count on it. It is for fraud disputes, not missing parcels.</p>
<p>Shopify describes <a href="https://www.shopify.com/enterprise/blog/how-to-prevent-and-manage-chargebacks-as-a-merchant" rel="noopener">Shopify Protect</a> as cover for fraud chargebacks on eligible Shop Pay orders in the US, shipped within seven days with tracking. One merchant learned the difference the hard way and <a href="https://community.shopify.com/t/how-can-shopify-protect-help-with-product-not-received-chargebacks/278594" rel="noopener">lost a $667 "product not received" dispute</a> on an order that was marked as protected and signed for.</p>

<h2 id="prevent">7. How do you prevent the next one?</h2>
<ul>
<li><strong>Use tracking on every order,</strong> and send the link as soon as the label is made.</li>
<li><strong>Promise a range you can keep.</strong> "5 to 8 business days" is safer than "fast delivery".</li>
<li><strong>Write before they do.</strong> If tracking has not moved for five days, send an update first.</li>
<li><strong>Ask for a signature on expensive orders.</strong> Pick an amount that would really hurt to lose.</li>
<li><strong>Use a bank statement name people recognize.</strong> Your store name, not your company number.</li>
<li><strong>Make contact easy.</strong> If your emails do not arrive, customers call the bank. Check that your <a href="../shopify-emails-going-to-spam/">Shopify emails are not going to spam</a>.</li>
</ul>
<p>Watch the total too. Too many disputes can lead to a <a href="../shopify-payouts-on-hold/">hold on your payouts</a>.</p>

<h2 id="help">8. When should you get help?</h2>
<p>If the same complaint keeps coming back, the cause is usually in the store: a delivery promise that is too short, or no message when a parcel is late. We can set up <a href="../../services/ai-automation-for-shopify/">Shopify automations</a> that warn you about parcels that have stopped moving, and fix how delivery is shown on your product pages. <a href="../../contact.html">Tell us what is happening</a>. We do not file disputes for you, and nobody can guarantee a win.</p>

<h2 id="faq">Common questions</h2>
<h3>Can I win a chargeback if tracking says delivered?</h3>
<p>Yes, but it is not certain. Your chance is better when the delivery address matches the checkout address, the delivery was before the dispute, and the customer said something that shows they have the item.</p>
<h3>What if the parcel was stolen after delivery?</h3>
<p>Proof of delivery still helps you, but banks do not always agree. Ask the customer to report it, check any insurance on the label, and decide if sending a replacement is cheaper than a dispute.</p>
<h3>Can I appeal if I lose?</h3>
<p>Shopify says decisions by the bank or card company are final and that it cannot overturn them. Put your best evidence in the first answer.</p>
<h3>How long does a chargeback take on Shopify?</h3>
<p>After you respond, up to 75 days.</p>
<h3>Can I block a customer who does this?</h3>
<p>You can refuse future orders from them. Tag the customer and use a Shopify Flow rule to hold their next order for a person to check.</p>
"""
},
{
"slug": "shopify-emails-going-to-spam",
"ctitle": "Shopify emails going to spam: fix the sender first",
"chi": ["going to spam"],
"title": "Shopify Emails Going to Spam? Fix the Sender Before You Change the Email",
"cover": "SPAM", "hi": ["Going", "Spam"], "tag": "Email",
"desc": "Shopify order emails going to spam? Learn how to authenticate your domain, add a DMARC record, test it in Gmail, and fix the habits that hurt delivery.",
"mins": 7, "date": "2026-12-28",
"body": f"""
<p>If your Shopify emails are going to spam, check the sender before you rewrite the email. Go to Settings, then Notifications, and look at Sender email. You need an address on your own domain, a status of Authenticated, and a DMARC record. If one is missing, Shopify may send from an address like store+123@shopifyemail.com, and customers do not recognize it. After that, look at who you email and how often.</p>

<p>This affects more stores than you would expect. In October 2026 a developer checked the public records of <a href="https://community.shopify.com/t/i-checked-68-shopify-stores-from-store-feedback-63-send-order-emails-without-domain-authentication-free-check/697993" rel="noopener">68 stores shared in the Shopify Community</a> and reported that 63 had not finished domain authentication. They sell a tool for this and it is a small group of mostly new stores, so read it as a warning and not as an average.</p>

<h2 id="which">1. Which emails are affected?</h2>
<p><strong>Short answer:</strong> Find out if it is every email or only marketing. The cause is different.</p>
{_table(["What goes to spam", "Most likely cause", "Start with"], [
 ("Order confirmations and marketing", "The sender is not authenticated", "Sections 2 and 3"),
 ("Marketing only", "Your list, how often you send, or the content", "Section 5"),
 ("Only one customer", "Their own mailbox settings", "Ask them to mark it as not spam"),
 ("Emails from an app", "The app sends from its own system", "Authenticate your domain inside that app too"),
 ("Nothing arrives at all", "Wrong address, or the notification is off", "The order timeline in Shopify"),
])}
<p>One more check: Gmail's Promotions tab is not spam. A marketing email there has arrived in the right place.</p>

<h2 id="sender">2. How do you set the sender correctly?</h2>
<p><strong>Short answer:</strong> Use an address on your own domain, then authenticate that domain in Shopify.</p>
<p>A free address such as yourstore@gmail.com cannot be authenticated for this. You need something like hello@yourstore.com. Then follow Shopify's <a href="https://help.shopify.com/en/manual/intro-to-shopify/initial-setup/setup-your-email" rel="noopener">sender email guide</a>:</p>
<ol>
<li>Go to Settings, then Notifications, then Sender email. Enter the address and save.</li>
<li>Open Email domain authentication.</li>
<li>If your domain is with Cloudflare, GoDaddy or IONOS, you can choose Authenticate automatically.</li>
<li>For other providers choose Manual setup. Copy each CNAME record into your domain settings exactly as shown.</li>
<li>Click I updated DNS records. The change can take up to 48 hours.</li>
</ol>
<p>If you bought the domain through Shopify, these records are managed for you. You can still check the status on the same page.</p>

<h2 id="dmarc">3. What is DMARC, and do you need it?</h2>
<p><strong>Short answer:</strong> Yes. It is one line of text in your domain settings, and the automatic setup does not add it.</p>
<p>DMARC tells Gmail, Yahoo and others what to do with an email that claims to be from you but fails the checks. Shopify gives this starting record:</p>
{_table(["Field", "What to enter"], [("Type", "TXT"), ("Name or host", "_dmarc"), ("Value", "v=DMARC1; p=none;")])}
<p>A domain can have only one DMARC record. If you already have one, edit it instead of adding a second. This small step is often the missing one. In a <a href="https://community.shopify.com/t/change-the-from-address-in-emails/646152" rel="noopener">July 2026 thread</a>, a merchant could not get rid of the shopifyemail.com address until, in their words, "I had to add a DMARC line to our records."</p>
<p>Be careful when you edit domain settings. Add what Shopify shows you and do not delete records you do not recognize, because your normal mailbox may depend on them.</p>

<h2 id="test">4. How do you test it?</h2>
<p><strong>Short answer:</strong> Send yourself a real order email and look for three passes.</p>
<ol>
<li>Place a test order using a Gmail address that has never received your emails.</li>
<li>Open the email in Gmail on a computer. Click the three dots, then Show original.</li>
<li>Look for SPF, DKIM and DMARC. Each one should say PASS.</li>
<li>Check the From address. It should be your domain.</li>
<li>Repeat with an Outlook or Yahoo address.</li>
</ol>
<p>Three passes prove who you are. They do not guarantee the inbox. Other merchants made that point clearly in an <a href="https://community.shopify.com/t/why-your-shopify-emails-land-in-spam-and-the-3-dns-records-that-fix-it/675091" rel="noopener">August 2026 discussion</a>: reputation, complaints and engagement still count.</p>

<h2 id="habits">5. All three pass and it still goes to spam?</h2>
<p><strong>Short answer:</strong> Then mailbox providers do not like how you send. Email fewer people who want it more.</p>
<p>Google's <a href="https://support.google.com/mail/answer/81126?hl=en" rel="noopener">sender rules</a> ask you to keep spam complaints below 0.1% and never reach 0.3%. That is very little:</p>
{_table(["Emails that reach Gmail", "Complaints at 0.1%", "Complaints at 0.3%"], [("1,000", "1", "3"), ("5,000", "5", "15"), ("20,000", "20", "60")])}
<p>So three annoyed people in a thousand is already a problem. To bring complaints down:</p>
<ul>
<li><strong>Never buy or import a list</strong> of people who did not ask to hear from you.</li>
<li><strong>Stop emailing people who never open.</strong> Send to those who opened, clicked or bought in the last 90 days, then widen slowly.</li>
<li><strong>Make unsubscribe easy to see.</strong> An unsubscribe is far better than a complaint.</li>
<li><strong>Keep adverts out of receipts.</strong> Google advises against mixing promotions into them.</li>
<li><strong>Clean up after bots.</strong> <a href="../shopify-fake-abandoned-checkouts/">Fake checkouts</a> fill your list with strangers, and your cart emails then go to them.</li>
</ul>

<h2 id="content">6. Does the wording matter?</h2>
<p>A little, but less than most advice says. There is no single banned word that sends an order email to spam. Avoid subjects in capital letters, one large image with no text, and shortened links. Write the subject so it matches the content. Our guide to <a href="../shopify-abandoned-cart-emails/">abandoned cart emails</a> has plain examples.</p>

<h2 id="meanwhile">7. What can you do while you wait?</h2>
<ul>
<li>Add one line to your thank you page: "Your confirmation comes from hello@yourstore.com. Please check spam if you do not see it."</li>
<li>Reply by hand to customers who say they heard nothing. Silence is how <a href="../shopify-chargeback-item-not-received/">item not received disputes</a> begin.</li>
<li>Pause large campaigns until the status says Authenticated.</li>
</ul>

<h2 id="help">8. When should you get help?</h2>
<p>If the status says Invalid DNS after two days, or everything passes and your marketing still goes to spam, ask someone to look at the domain and the list together. We set up email flows and store automations as part of our <a href="../../services/ai-automation-for-shopify/">AI automation service</a>. <a href="../../contact.html">Send us your store link</a> and we will tell you what we see. No one can promise the inbox every time.</p>

<h2 id="faq">Common questions</h2>
<h3>Why do my Shopify emails come from shopifyemail.com?</h3>
<p>Because your domain is not authenticated, the DMARC record is missing, or your sender is a free address such as Gmail. Shopify then replaces the address so the email can still be sent.</p>
<h3>Can I use a Gmail address as my Shopify sender email?</h3>
<p>You can enter it, but it cannot be authenticated, so customers will see a Shopify address instead. Use an address on your own domain.</p>
<h3>How long does domain authentication take?</h3>
<p>Often less than a day. Shopify says domain changes can take up to 48 hours.</p>
<h3>Do I need to add an SPF record for Shopify?</h3>
<p>Not a separate one. Shopify says the CNAME records cover SPF and DKIM. You add the DMARC record yourself.</p>
<h3>Why am I getting strange report emails after adding DMARC?</h3>
<p>They are normal reports from Google and Yahoo. They stop if you remove the "rua" part of your DMARC record, or you can send them to a separate mailbox.</p>
"""
},
{
"slug": "shopify-shipping-not-available-at-checkout",
"ctitle": "Shipping not available at Shopify checkout: find the cause",
"chi": ["Shipping not available"],
"title": "\u201cShipping Not Available\u201d at Shopify Checkout: How to Find the Cause and Fix It",
"cover": "SHIPPING", "hi": ["Not", "Available"], "tag": "Store setup",
"desc": "Customers see \u201cShipping not available\u201d at your Shopify checkout? Test it in five minutes, then check rates, markets, profiles, stock and discounts in order.",
"mins": 7, "date": "2026-12-28",
"body": f"""
<p>"Shipping not available" at Shopify checkout means no shipping rate matches that cart and that address. The usual causes are a country with no rate, a price or weight your rates do not cover, a product in the wrong shipping profile, or stock at a location that does not ship there. Test one product to one address first. If that works, change one thing at a time until it breaks.</p>

<p>It is worth fixing today, because the customer was ready to pay. In <a href="https://community.shopify.com/t/usa-shipping-error/592500" rel="noopener">March 2026</a> a merchant found that nobody in the United States could check out, while other countries worked. In <a href="https://community.shopify.com/t/issue-summary-flat-rates-not-triggering-at-checkout/614260" rel="noopener">April</a> another had free shipping over a set amount, and a cart above that amount got no rate at all.</p>

<h2 id="test">1. How do you find the cause in five minutes?</h2>
<p><strong>Short answer:</strong> Use a new checkout and change one thing at a time.</p>
<p>Do not test with an old abandoned checkout, because Shopify says it keeps the old rates. Open a private window and run these tests:</p>
{_table(["Test", "If it fails", "Go to"], [
 ("One normal product, your own country", "The basic rate or the location is wrong", "Sections 2 and 5"),
 ("Same product, the customer's country", "That country has no market or no rate", "Section 2"),
 ("Same address, the customer's product", "The product, its profile or its stock", "Sections 4 and 5"),
 ("The customer's full cart", "Two profiles, or a price or weight not covered", "Sections 3 and 4"),
 ("Same cart, without the discount code", "The discount moved the cart out of a rate", "Section 3"),
])}

<h2 id="country">2. Does the country have a market and a rate?</h2>
<p><strong>Short answer:</strong> It needs both. A country can be in a market and still have no shipping rate.</p>
<ol>
<li>Open Markets and check that the country is in an active market.</li>
<li>Go to Settings, then Shipping and delivery, and open the profile the product uses.</li>
<li>Check that the country is inside a shipping zone, and that the zone has at least one rate.</li>
<li>For the US, Canada or Australia, check that every state or province you serve is selected.</li>
</ol>
<p><strong>Your settings may look different.</strong> Shopify is <a href="https://help.shopify.com/en/manual/fulfillment/setup/shipping-options/whats-changing-with-shipping" rel="noopener">moving shipping from profiles to Markets</a>, one group of stores at a time. If your store has been upgraded, you manage rates inside each market. Shipping apps may need new permission, and an app that is not compatible can leave its rates missing. Stores can switch back until July 1, 2027, but changes made after the upgrade are lost.</p>

<h2 id="gap">3. Do your rates cover every cart?</h2>
<p><strong>Short answer:</strong> Look for amounts that fall between two rates, and remember that discounts count.</p>
<p>Price based rates use the total <em>after</em> discounts and before tax. That creates gaps you do not see in the settings. Here is an example with two rates: $6 for orders from $0 to $45, and free shipping from $50.</p>
{_table(["Cart", "After discount", "What the customer sees"], [
 ("$40", "$40.00", "$6 shipping"),
 ("$47", "$47.00", "Shipping not available"),
 ("$55", "$55.00", "Free shipping"),
 ("$55 with 10% off", "$49.50", "Shipping not available"),
])}
<p>The fix is simple. Let the first rate run up to $49.99. Better still, keep one flat rate with no conditions as a safety net, so that every cart finds something.</p>
<p>For weight based rates, check that every product has a weight and that the heaviest cart is covered. Shopify also adds the weight of your default package. A cart of exactly 5 kg can become 5.2 kg and pass your last limit.</p>

<h2 id="profile">4. Are the products in different shipping profiles?</h2>
<p><strong>Short answer:</strong> When a cart mixes profiles, each profile needs a rate for that address. If one has none, the whole cart can fail.</p>
<p>This explains the most confusing version: each product ships alone, but not together. A merchant described it in <a href="https://community.shopify.com/t/solved-documented-mixed-ups-freight-products-from-the-same-location-can-cause-shipping-not-available/669940" rel="noopener">August 2026</a> with small parcels and heavy freight items in one cart. To fix it:</p>
<ul>
<li>Open every profile and check that it has the same countries as your main one.</li>
<li>Move products back to the general profile unless they really need their own rates.</li>
<li>Use the same rate name in each profile, with the same capital letters. Shopify combines rates only when the names match exactly.</li>
<li>Check profiles made by apps, such as print on demand and dropshipping apps. They can reset your changes.</li>
</ul>

<h2 id="stock">5. Can the location ship it?</h2>
<p><strong>Short answer:</strong> The product must be in stock at an active location that has rates for that country.</p>
<ul>
<li>In Settings, then Locations, check that the location is active, has a full address, and is allowed to fulfill online orders.</li>
<li>On the product page, check which location holds the stock.</li>
<li>Check that the item is set as a physical product. Shopify does not show shipping rates for digital products.</li>
<li>In the shipping profile, look for "Not shipping from this location". New app locations often start like that.</li>
</ul>

<h2 id="carrier">6. Do you use live carrier rates?</h2>
<p><strong>Short answer:</strong> Live rates fail when the carrier cannot price the parcel. Add a flat rate as a backup.</p>
<p>Carrier rates need a product weight, a valid address and a package the carrier accepts. If your default box belongs to one carrier, only that carrier's services appear. A backup flat rate means a carrier fault does not stop your sales. The full list of checks is on Shopify's <a href="https://help.shopify.com/en/manual/fulfillment/setup/shipping-rates/troubleshooting" rel="noopener">shipping troubleshooting page</a>.</p>

<h2 id="stop">7. How do you stop it from coming back?</h2>
<ol>
<li>Write down five test carts: one small, one large, one mixed, one with a discount, and one to another country.</li>
<li>Run them after any change to shipping, markets, locations, apps or discounts.</li>
<li>Say clearly on your shipping page which countries you serve, so other visitors do not reach checkout for nothing.</li>
<li>Watch how many people reach checkout and do not finish. A sudden drop for one country is an early warning. Our guide to <a href="../shopify-traffic-but-no-sales/">traffic but no sales</a> shows where to look.</li>
</ol>

<h2 id="help">8. When should you get help?</h2>
<p>Get help if you ship to several countries from several locations, or if an app keeps changing your rates. We check shipping, checkout and product setup when we <a href="../../services/shopify-store-design/">build or rebuild a Shopify store</a>, and our <a href="../../audit.html">free store audit</a> is a good first look. You can also <a href="../../contact.html">send us the cart and country that fail</a>.</p>

<h2 id="faq">Common questions</h2>
<h3>Why does Shopify say my order cannot be shipped to the selected address?</h3>
<p>No rate matches that address and cart. Check that the country is in a market, that it has a rate, and that the cart's price and weight fall inside that rate.</p>
<h3>Why does shipping work for one product but not another?</h3>
<p>The second product is probably in another shipping profile, has no stock at a location that ships there, or has no weight.</p>
<h3>Why is free shipping not showing at checkout?</h3>
<p>The cart may be below the limit after a discount, or one product may belong to a profile without the free rate.</p>
<h3>Can I change the "Shipping not available" message?</h3>
<p>Fixing the rate is better than changing the text. If you do not serve a country, remove it from your markets so it cannot be selected.</p>
<h3>Do I need a shipping app?</h3>
<p>Most small stores do not. Flat rates in Shopify are enough to start. An app helps when you need rules by postcode, product or box size.</p>
"""
},
{
"slug": "shopify-store-no-reviews-build-trust",
"ctitle": "New Shopify store with no reviews: how to earn trust",
"chi": ["no reviews"],
"title": "New Shopify Store With No Reviews? How to Earn Trust Before the First Sale",
"cover": "TRUST", "hi": ["No", "Reviews?"], "tag": "CRO",
"desc": "No reviews on your new Shopify store yet? See what to show instead, how to get your first five honest reviews, and which shortcuts can break the rules.",
"mins": 7, "date": "2026-12-28",
"body": f"""
<p>A new Shopify store with no reviews can still earn trust. Show who is behind it, use your own photos, give the full delivery cost and time, make returns clear, and put a real way to contact you on every page. Then ask every early customer for an honest review. Your first goal is five real reviews on one product, not fifty across the store.</p>

<p>Store owners describe it as a circle: no sales without reviews, and no reviews without sales. One asked in <a href="https://community.shopify.com/t/title-new-store-with-zero-sales-how-do-i-get-my-first-reviews-when-reviews-are-what-drive-sales/650517" rel="noopener">July 2026</a> how to get first reviews with no customers at all. Another asked in <a href="https://community.shopify.com/t/how-do-you-build-trust-quickly-on-a-fresh-shopify-store-with-no-reviews/600171" rel="noopener">April</a> how to build trust quickly on a fresh store. The replies agreed on more than they disagreed, and we have added what the research and the law say.</p>

<h2 id="matter">1. How much do reviews really matter?</h2>
<p><strong>Short answer:</strong> A lot, but the first five do most of the work.</p>
<p>The <a href="https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales" rel="noopener">Spiegel Research Center</a> at Northwestern University found that a product with five reviews was 270% more likely to be bought than the same kind of product with none. After about five, each extra review added much less. The study is from 2017, so use it as a direction and not as a promise. Two more findings help a small store:</p>
<ul>
<li><strong>You do not need a perfect score.</strong> Buying was most likely at an average of about 4.0 to 4.7. A perfect 5.0 can look too good to be true.</li>
<li><strong>Reviews matter more for expensive products.</strong> If you sell a $15 item, clear photos and a fair return rule may be enough at first.</li>
</ul>

<h2 id="show">2. What can you show before you have reviews?</h2>
<p><strong>Short answer:</strong> Answer the four doubts every stranger has about a new store.</p>
{_table(["The doubt", "What answers it", "Where to put it"], [
 ("Is this a real business?", "Business name, address or country, an email on your own domain", "Footer and contact page"),
 ("Who is behind it?", "Your name, your photo, and why you sell this", "About page"),
 ("Will it look like the picture?", "Your own photos and a short phone video, with a hand or a ruler for size", "Product page"),
 ("What if it goes wrong?", "Delivery cost, delivery time and return rule in plain words", "Next to the buy button"),
])}
<p>In the April thread a merchant advised against About pages written by AI, and we agree. A plain paragraph in your own words, with one photo of you packing an order, does more than three polished ones.</p>

<h2 id="avoid">3. What makes a new store look fake?</h2>
<p><strong>Short answer:</strong> Pressure, copied content, and claims nobody can check.</p>
<ul>
<li>A countdown that starts again when you refresh the page.</li>
<li>"247 people are viewing this" on a store that opened last week.</li>
<li>Logos of newspapers that never wrote about you.</li>
<li>Only supplier photos, which shoppers can find on ten other sites.</li>
<li>A Gmail address as the only contact.</li>
<li>Policy pages that still show another store's name.</li>
<li>Ten trust badges in a row. One line about secure payment is enough.</li>
</ul>
<p>Ask someone who has never seen the store to look at it for ten seconds on a phone. Then ask, "Would you put your card in here?" Fix the first thing they mention.</p>

<h2 id="five">4. How do you get your first five reviews?</h2>
<p><strong>Short answer:</strong> Help a few buyers personally, then ask each one, once, at the right time.</p>
<ol>
<li><strong>Choose one product.</strong> Five reviews on one product are worth more than one review on five.</li>
<li><strong>Find the first buyers by hand.</strong> People you have helped in a group, local customers, or followers who already ask questions.</li>
<li><strong>Put a note in the box.</strong> A real sentence, your name, and a short link to leave a review.</li>
<li><strong>Ask after they have used it.</strong> A few days after delivery for a T shirt, two or three weeks for skincare.</li>
<li><strong>Make it one question.</strong> "What would you tell a friend about it?" gets better answers than "Please leave 5 stars."</li>
<li><strong>Ask for a photo.</strong> One ordinary photo from a buyer is stronger than a paragraph.</li>
</ol>
<p>Plan for silence. If one buyer in ten writes a review, you need about 50 orders for five. If you write to each person yourself and one in four answers, you need about 20. Those rates are examples, not averages, so count your own.</p>
<p>Check that your request arrives, too. Many new stores have <a href="../shopify-emails-going-to-spam/">emails going to spam</a> and never know it.</p>

<h2 id="rules">5. What is not allowed?</h2>
<p><strong>Short answer:</strong> You may ask for honest reviews. You may not buy good ones or invent them.</p>
<p>In the United States the <a href="https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers" rel="noopener">FTC's rule on reviews</a> has applied since October 21, 2024, and knowing violations can bring penalties. Other countries have their own rules. In simple terms:</p>
{_table(["Idea", "Is it fine?"], [
 ("A discount for any honest review, clearly disclosed", "Usually yes, if you never ask for a positive one"),
 ("A free product for a 5 star review", "No"),
 ("Reviews from family or staff", "Only if the relationship is clearly stated"),
 ("Buying a pack of reviews", "No"),
 ("Copying reviews from a supplier's page", "Do not. They are not about your store or your service"),
 ("Hiding every bad review", "No. Answer them instead"),
])}
<p>Your review app may have stricter rules, so read those as well. This is general information, not legal advice.</p>

<h2 id="bad">6. What if the first review is bad?</h2>
<p><strong>Short answer:</strong> Reply in public, fix the problem, and leave the review where it is.</p>
<p>Thank them, say what went wrong, and say what you did. Keep it to three sentences. The next shopper is not looking for a store with no problems. They want to see how you behave when there is one.</p>

<h2 id="week">7. What can you do this week?</h2>
<ol>
<li><strong>Monday:</strong> Rewrite the About page yourself and add your photo.</li>
<li><strong>Tuesday:</strong> Take six new photos and one short video of your main product.</li>
<li><strong>Wednesday:</strong> Put delivery cost, delivery time and returns next to the buy button.</li>
<li><strong>Thursday:</strong> Set up an email address on your own domain, and remove false countdowns and extra badges.</li>
<li><strong>Friday:</strong> Do the ten second test with three people.</li>
<li><strong>Weekend:</strong> Write personally to ten people who might really need the product.</li>
</ol>

<h2 id="help">8. When should you get help?</h2>
<p>If people reach the store, look at the product and still leave, trust may be only one of the reasons. Read our guide to <a href="../shopify-traffic-but-no-sales/">traffic but no sales</a>, then try the <a href="../../audit.html">free store audit</a>. If you want the pages planned and built for you, see our <a href="../../services/shopify-store-design/">Shopify store design service</a>. We will never add invented reviews to a store, and we cannot promise a number of sales.</p>

<h2 id="faq">Common questions</h2>
<h3>Can I get sales on Shopify without reviews?</h3>
<p>Yes. Every store made its first sale with none. Clear photos, a real person behind the store, honest delivery details and an easy return rule matter most at this stage.</p>
<h3>How many reviews do I need?</h3>
<p>Aim for five on your main product first. Research from Northwestern University found that most of the benefit comes from those.</p>
<h3>Can I give free products in exchange for reviews?</h3>
<p>You can offer a free product for an honest review if you say so clearly and never ask for a positive one. Check your review app's rules first.</p>
<h3>Should I hide the review section until I have some?</h3>
<p>Yes, we would. "0 reviews" on every product tells shoppers they are the first. Show the section once a product has a review.</p>
<h3>Do trust badges work?</h3>
<p>One or two that are true can help near the payment button. A long row of badges on an unknown store often has the opposite effect.</p>
"""
},
]
