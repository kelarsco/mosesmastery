"""German section (/de/). Genuine German copy, not machine-style translation. Edit here, then run: python3 tools/build_blog.py
Rules: no invented results, clients, offices or guarantees. Prices match the English site (US dollars).
{p} is replaced by the relative path prefix of each page."""

NOTE_EN = '<p><em>Hinweis: Die verlinkten Leistungsseiten ohne deutsche Fassung sind auf Englisch.</em></p>'

from offer import AUDIT_LINE_DE, CREDIT_DE

DE_PAGES = [
{
"slug": "",  # /de/
"en_twin": "",  # English home
"nav": "Start",
"title": "Shopify Designer und Marketing für Online-Shops",
"stitle": "Shopify Designer & Marketing für Online-Shops | Moses Mastery",
"h1": "Shopify Designer für Design, Conversion, Werbung und KI",
"desc": "Moses Daniel gestaltet, baut und optimiert Shopify-Shops für Marken in Deutschland, den USA, Großbritannien und Australien. Festpreis-Angebot nach kurzer Prüfung.",
"lead": "Ein Shop, der gut aussieht, aber Besucher nicht zum Kauf führt, ist nur ein teurer Katalog. Moses Mastery hilft Online-Händlern, Shopify-Shops zu gestalten, zu optimieren und zu skalieren, damit aus Besuchern Kunden werden.",
"sections": [
("Was wir für Online-Shops tun", """<ul>
<li><strong><a href="{p}de/shopify-agentur/">Shopify Webdesign und Entwicklung</a></strong>: neue Shops, Theme-Anpassungen und Relaunches, mobil zuerst gedacht.</li>
<li><strong><a href="{p}de/shopify-seo-agentur/">Shopify SEO</a></strong>: technische Basis, Produkt- und Kategorieseiten, strukturierte Daten und Inhalte, die zu den Suchanfragen Ihrer Kunden passen.</li>
<li><strong><a href="{p}services/shopify-conversion-rate-optimization/">Conversion-Optimierung und Shop-Audits</a></strong> (Seite auf Englisch): Wo springen Besucher ab, und welche Änderungen bringen am meisten?</li>
<li><strong><a href="{p}services/meta-ads-for-shopify/">Meta-, Google- und TikTok-Werbung</a></strong> (Seite auf Englisch): Kampagnen mit sauberem Tracking, Kreativ-Tests und Retargeting.</li>
<li><strong><a href="{p}services/google-merchant-center-optimization/">Google Merchant Center</a></strong> (Seite auf Englisch): Einrichtung, Produktfeed und Hilfe bei abgelehnten Produkten oder gesperrten Konten.</li>
<li><strong><a href="{p}services/ai-automation-for-shopify/">KI-Automatisierung</a></strong> (Seite auf Englisch): Produkttexte, Support-Antworten und wiederkehrende Abläufe.</li></ul>"""),
("Für wen ist das gedacht?", "<p>Für Gründer, die ihren ersten Shopify-Shop starten, für Marken, die von einer anderen Plattform zu Shopify wechseln, und für Shop-Betreiber, deren Design oder Zahlen nicht mehr zur Qualität der Produkte passen. Erfahrung besteht unter anderem in den Bereichen Mode und Streetwear, Schmuck, Nahrungsergänzung und Wellness, Hautpflege, Food und Getränke sowie Haustierbedarf.</p>"),
("So arbeiten wir", """<ol><li><strong>Analyse.</strong> Wir sehen uns Produkte, Zielgruppe, Wettbewerber und vorhandene Zahlen an.</li>
<li><strong>Plan.</strong> Sie erhalten eine klare Liste, was wir ändern und was nicht Teil des Angebots ist.</li>
<li><strong>Umsetzung.</strong> Design, Entwicklung oder Optimierung direkt in Shopify.</li>
<li><strong>Messung.</strong> Wir prüfen die Ergebnisse anhand Ihrer echten Zahlen und passen an.</li></ol>
<p>Wir versprechen keine bestimmten Umsätze oder Rankings. Ergebnisse hängen von Produkt, Angebot, Wettbewerb und Budget ab. Wir berichten, was gemessen wurde.</p>"""),
("Preise", "<p>Die Preise sind Ausgangspunkte in US-Dollar. <strong>Store-Launch-Pakete</strong> sind Einmalprojekte: Starter ab 500 US-Dollar, Growth ab 1.500 US-Dollar und Premium ab 5.000 US-Dollar. <strong>Growth-Marketing-Pläne</strong> laufen monatlich und beginnen bei 2.000 US-Dollar pro Monat; das Werbebudget zahlen Sie direkt an die Werbeplattformen und es ist nicht enthalten. Nach Ihrer Anfrage erhalten Sie ein Festpreis-Angebot, das zu Umfang und Zielen Ihres Shops passt. Hinweis: Preise sind netto zu verstehen; eventuell anfallende Umsatzsteuer richtet sich nach Ihrer Situation. Alle Pakete im Überblick finden Sie auf der Seite <a href=\"{p}de/preise/\">Preise</a>.</p>"),
("Kostenloser Store-Scan", "<p>Fügen Sie Ihren Shop-Link in den <a href=\"{p}audit.html\">kostenlosen Store-Scan</a> ein (Seite auf Englisch). Sie sehen in wenigen Sekunden eine Bewertung zu Ladezeit, Mobilnutzung, SEO-Grundlagen und weiteren Bereichen, ohne Anmeldung.</p>"),
("In welcher Sprache läuft die Zusammenarbeit?", "<p>Projekte, Angebote und Support laufen auf Englisch. Diese deutschen Seiten gibt es, damit Sie Leistungen, Ablauf und Preise vorab in Ruhe auf Deutsch nachlesen können.</p>"),
],
"faqs": [
("Was macht Moses Mastery?", "Moses Mastery gestaltet, baut und optimiert Shopify-Shops. Dazu gehören Webdesign und Entwicklung, SEO, Conversion-Optimierung, Meta-, Google- und TikTok-Werbung, Google Merchant Center und KI-Automatisierung."),
("Arbeiten Sie nur mit Shopify?", "Der Schwerpunkt liegt auf Shopify. Zusätzlich gibt es Unterstützung bei der Optimierung von Etsy-Shops."),
("Was kostet ein Shopify-Shop bei Moses Mastery?", "Store-Launch-Pakete beginnen bei 500 US-Dollar (Starter), 1.500 US-Dollar (Growth) und 5.000 US-Dollar (Premium). Der endgültige Preis hängt von Anzahl der Produkte, Seiten und Funktionen ab und wird als Festpreis angeboten."),
("Kann ich meinen bestehenden Shop prüfen lassen?", "Ja. Nutzen Sie den kostenlosen Store-Scan oder senden Sie Ihren Shop-Link über die Kontaktseite. Sie sehen, wo wir anfangen würden."),
("Garantieren Sie Rankings oder Umsätze?", "Nein. Niemand kann Platz eins bei Google oder einen bestimmten Umsatz garantieren. Wir setzen sauberes Tracking auf und berichten echte Zahlen."),
],
"related": [],
},
{
"slug": "shopify-agentur",
"en_twin": "services/shopify-store-design/",
"nav": "Shopify Agentur",
"title": "Shopify Agentur: Webdesign und Entwicklung",
"stitle": "Shopify Agentur & Webdesign für Online-Shops | Moses Mastery",
"h1": "Shopify Agentur: Webdesign und Entwicklung für Ihren Online-Shop",
"desc": "Shopify Webdesign und Entwicklung: neue Shops, Theme-Anpassungen und Relaunches, mobil zuerst und auf Conversion ausgelegt. Pakete ab 500 US-Dollar.",
"lead": "Gutes Shopify Webdesign beantwortet eine Frage: Was gibt diesem Besucher genug Vertrauen, um zu kaufen? Wir gestalten und bauen Shopify-Shops, die Produkte klar zeigen, mobil schnell laden und Kunden sicher zum Kauf führen.",
"sections": [
("Was wir gestalten und bauen", """<ul><li><strong>Neue Shopify-Shops</strong>: Struktur, Theme-Einrichtung, Kategorien, Produktseiten, Zahlungsarten, Versand und Rechtsseiten.</li>
<li><strong>Theme-Anpassung</strong>: ein bestehendes Theme so verändern, dass es zu Ihrer Marke passt und besser verkauft, ohne den ganzen Shop neu zu bauen.</li>
<li><strong>Relaunch</strong>: neues Design und besserer Kaufprozess für einen Shop, der bereits Umsatz macht.</li>
<li><strong>Produktseiten und Warenkorb</strong>: dort fallen die meisten Kaufentscheidungen.</li>
<li><strong>Grundeinrichtung</strong>: Zahlungsanbieter, SSL-Zertifikat, mehrsprachig und mehrwährig sowie Seiten für Datenschutz, Bedingungen und Richtlinien.</li></ul>"""),
("Besonderheiten für Shops in Deutschland", """<p>Für den deutschen Markt sind ein paar Dinge wichtig. Viele Kunden erwarten Zahlungsarten wie PayPal, Kreditkarte, Klarna oder SEPA-Lastschrift, soweit Ihr Zahlungsanbieter sie unterstützt. Preise sollten klar inklusive oder exklusive Steuern ausgewiesen sein, und Versandkosten und Lieferzeiten müssen verständlich sein. Online-Shops benötigen in der Regel ein Impressum, eine Datenschutzerklärung und eine Widerrufsbelehrung. Wir richten diese Seiten technisch ein und platziere sie im Shop. Die Rechtstexte selbst sollten Sie von einer Rechtsberatung oder einem spezialisierten Anbieter erstellen lassen, denn wir bieten keine Rechtsberatung an.</p>"""),
("So läuft ein Projekt ab", """<ol><li><strong>Analyse.</strong> Produkte, Zielgruppe, Wettbewerber und bestehende Zahlen.</li>
<li><strong>Plan.</strong> Seitenstruktur, Funktionen und Umfang werden festgelegt, bevor das Design beginnt.</li>
<li><strong>Design und Umsetzung.</strong> Mobil zuerst, weil der Großteil des Shop-Traffics vom Smartphone kommt.</li>
<li><strong>Test und Start.</strong> Checkout, Zahlungen, Ladezeit und Tracking werden vor dem Livegang geprüft.</li>
<li><strong>Übergabe.</strong> Sie erhalten eine Einführung, damit Sie Produkte und Inhalte selbst pflegen können.</li></ol>"""),
("Preise", "<p>Store-Launch-Pakete sind Einmalprojekte: <strong>Starter ab 500 US-Dollar, Growth ab 1.500 US-Dollar, Premium ab 5.000 US-Dollar</strong>. Das sind Ausgangspunkte. Nachdem Sie Ihren Shop-Link und Ihre Ziele geschickt haben, erhalten Sie ein Festpreis-Angebot, bevor die Arbeit beginnt. Alle Pakete im Überblick finden Sie auf der Seite <a href=\"{p}de/preise/\">Preise</a>.</p>"),
],
"faqs": [
("Was kostet ein Shopify-Shop?", "Die Store-Launch-Pakete von Moses Mastery beginnen bei 500 US-Dollar (Starter), 1.500 US-Dollar (Growth) und 5.000 US-Dollar (Premium). Der endgültige Preis hängt von der Anzahl der Produkte, Seiten und individuellen Funktionen ab."),
("Bauen Sie ein eigenes Theme oder passen Sie ein bestehendes an?", "Beides ist möglich. Viele Shops sind mit einem angepassten Premium-Theme gut bedient, das schneller und günstiger ist. Individuelle Funktionen kommen dazu, wenn der Shop sie wirklich braucht."),
("Funktioniert mein Shop gut auf dem Smartphone?", "Ja. Die Gestaltung geht von der mobilen Ansicht aus und wird auf echten Smartphone-Größen geprüft."),
("Können Sie meinen bestehenden Shopify-Shop überarbeiten?", "Ja. Ein Relaunch übernimmt Produkte, Apps und Daten und verbessert Layout, Produktseiten und Kaufprozess."),
("Arbeiten Sie auf Deutsch?", "Projekte, Angebote und Support laufen auf Englisch. Die deutschen Seiten dienen dazu, Leistungen und Preise vorab auf Deutsch zu erklären."),
],
"related": ["seo"],
},
{
"slug": "shopify-seo-agentur",
"en_twin": "services/shopify-seo/",
"nav": "Shopify SEO Agentur",
"title": "Shopify SEO Agentur: Mehr passende Besucher",
"stitle": "Shopify SEO Agentur für Online-Shops | Moses Mastery",
"h1": "Shopify SEO Agentur: Sichtbarkeit für Ihren Online-Shop",
"desc": "Shopify SEO für Online-Shops: technische Optimierung, Produkt- und Kategorieseiten, strukturierte Daten und Inhalte. Ohne Ranking-Versprechen, mit echten Zahlen.",
"lead": "SEO bringt Besucher, die schon nach Ihren Produkten suchen. Wir optimieren Shopify-Shops so, dass Suchmaschinen sie verstehen und Kunden die richtigen Seiten finden, vom technischen Fundament bis zur einzelnen Produktseite.",
"sections": [
("Was Shopify SEO umfasst", """<ul><li><strong>Technische Basis</strong>: Indexierung, Sitemap, Canonical-Tags, doppelte Seiten, Weiterleitungen und Ladezeit.</li>
<li><strong>Produkt- und Kategorieseiten</strong>: Seitentitel, Meta-Beschreibungen, Überschriften, Bildbeschreibungen und klare Produkttexte.</li>
<li><strong>Strukturierte Daten</strong>: Produktdaten, die Suchmaschinen verstehen, zum Beispiel Preis und Verfügbarkeit.</li>
<li><strong>Interne Verlinkung</strong>: damit wichtige Seiten leicht erreichbar sind und Autorität weitergeben.</li>
<li><strong>Inhalte</strong>: Ratgeber und Kategorietexte, die echte Fragen Ihrer Kunden beantworten und zu Produkten führen.</li></ul>"""),
("Ablauf", """<ol><li><strong>SEO-Audit.</strong> Wir prüfen den Shop technisch und inhaltlich und sehen uns an, wofür Sie bereits Impressionen bekommen.</li>
<li><strong>Prioritäten.</strong> Sie erhalten eine nach Wirkung sortierte Liste.</li>
<li><strong>Umsetzung.</strong> Wir setzen die Änderungen direkt in Shopify um.</li>
<li><strong>Messung.</strong> Wir verfolgen Klicks, Impressionen und Positionen in der Google Search Console.</li></ol>"""),
("Ehrlich zu Ergebnissen", "<p>SEO braucht Zeit, bei umkämpften Begriffen oft mehrere Monate. Niemand kann Platz eins bei Google oder eine Nennung in KI-Suchen garantieren. Wir versprechen saubere Arbeit, klare Prioritäten und Berichte mit echten Zahlen.</p>"),
("Preise", "<p>Einzelne SEO-Projekte werden als Festpreis auf Ihren Shop zugeschnitten. Fortlaufende SEO-Betreuung ist Teil der <a href=\"{p}de/meta-google-werbung-shopify/\">Growth-Marketing-Pläne</a> ab 2.000 US-Dollar pro Monat. Alle Pakete im Überblick finden Sie auf der Seite <a href=\"{p}de/preise/\">Preise</a>.</p>"),
],
"faqs": [
("Was ist Shopify SEO?", "Shopify SEO bedeutet, einen Shopify-Shop so zu optimieren, dass er in Suchmaschinen besser gefunden wird: durch technische Verbesserungen, optimierte Produkt- und Kategorieseiten und hilfreiche Inhalte."),
("Wie lange dauert es, bis SEO wirkt?", "Technische Verbesserungen können sich innerhalb von Wochen zeigen. Bei umkämpften Begriffen dauert es meist mehrere Monate, bis sich Positionen verlässlich ändern."),
("Garantieren Sie Platz eins bei Google?", "Nein. Das kann niemand ehrlich versprechen. Rankings hängen von Wettbewerb, Inhalten, Verlinkung und Zeit ab."),
("Optimieren Sie auch für KI-Suchen wie ChatGPT?", "Wir sorgen dafür, dass Inhalte klar, gut strukturiert und für Crawler zugänglich sind, was auch KI-Suchen hilft. Eine Nennung können wir nicht garantieren."),
("Arbeiten Sie auf Deutsch?", "Projekte, Angebote und Support laufen auf Englisch. Deutsche Seitentexte im Shop können in Absprache mit einem muttersprachlichen Texter oder Ihnen erstellt werden."),
],
"related": [],
},

{
"slug": "shopify-conversion-optimierung",
"en_twin": "services/shopify-conversion-rate-optimization/",
"nav": "Conversion-Optimierung",
"title": "Shopify Conversion-Optimierung (CRO) und Shop-Audits",
"stitle": "Shopify Conversion-Optimierung (CRO) & Audit | Moses Mastery",
"h1": "Shopify Conversion-Optimierung (CRO) und Shop-Audits",
"desc": "Shopify CRO und Shop-Audit: Wir finden, wo Besucher abspringen, und verbessern Produktseiten, Warenkorb, Checkout, Ladezeit und Vertrauen. Wachstumspläne ab 2.000 US-Dollar pro Monat.",
"lead": "Wenn Ihr Shop schon Besucher hat, aber wenige Bestellungen, ist der schnellste Hebel meist nicht mehr Werbung, sondern die Stellen, an denen Kunden abspringen. Wir prüfen Ihren Kaufprozess, finden die größten Lecks und beheben sie in der Reihenfolge ihrer Wirkung.",
"sections": [
("Was eine CRO-Zusammenarbeit umfasst", """<ul><li><strong>Funnel-Analyse</strong>: Sitzungen, Produktansichten, Warenkorb, Checkout und Kauf, um zu sehen, wo Besucher abspringen.</li>
<li><strong>Shop-Audit</strong>: Startseite, Navigation, Kategorie- und Produktseiten, Warenkorb, Checkout, Ladezeit und Vertrauenssignale.</li>
<li><strong>Priorisierte Maßnahmen</strong>: eine Rangliste, damit die Änderungen mit der größten Wirkung zuerst kommen.</li>
<li><strong>Umsetzung</strong>: Wir setzen die Änderungen um, statt nur einen Bericht zu liefern.</li>
<li><strong>Messung</strong>: Jede Änderung wird an Ihren Zahlen geprüft, damit Sie wissen, was funktioniert hat.</li></ul>"""),
("Typische Probleme, die wir finden", "<p>Langsame mobile Seiten, Produktseiten, auf denen der Warenkorb-Button untergeht, unklare Angaben zu Versand und Rückgabe, schwache Produktfotos, Bewertungen weit weg vom Preis und Checkouts mit unnötigen Hürden. Die <a href=\"{p}blog/shopify-conversion-rate-optimization-checklist/\">CRO-Checkliste mit 12 Maßnahmen</a> und die <a href=\"{p}blog/shopify-store-audit-checklist/\">Checkliste für Shop-Audits</a> (beide auf Englisch) zeigen die Vorgehensweise im Detail.</p>"),
("Was wir von Ihnen brauchen", "<p>Den Link zu Ihrem Shop und idealerweise Lesezugriff auf die Shopify-Analysen. Wenn noch kein Tracking eingerichtet ist, ist das der erste Schritt, denn was nicht gemessen wird, lässt sich nicht verbessern.</p>"),
("Preise", "<p><strong>" + AUDIT_LINE_DE + "</strong> " + CREDIT_DE + "</p><p>Einzelne Optimierungen werden separat angeboten. Laufende Growth-Marketing-Pläne, die Conversion-Optimierung enthalten, beginnen bei 2.000 US-Dollar pro Monat (das Werbebudget zahlen Sie direkt an die Werbeplattformen, es ist nicht enthalten). <a href=\"{p}de/kontakt/\">Senden Sie den Link zu Ihrem Shop</a> für ein Angebot. Alle Pakete im Überblick finden Sie auf der Seite <a href=\"{p}de/preise/\">Preise</a>.</p>"),
],
"faqs": [
("Was ist Conversion-Optimierung für Shopify?", "Conversion-Optimierung (CRO) bedeutet, Ihren Shop so zu verbessern, dass ein größerer Anteil der Besucher zu Kunden wird. Dazu werden Produktseiten, Navigation, Warenkorb, Checkout, Ladezeit und Vertrauen anhand Ihrer eigenen Shop-Daten verbessert."),
("Wie lange dauert es, bis CRO Ergebnisse zeigt?", "Manche Maßnahmen, etwa schnellere Ladezeiten und klarere Produktseiten, lassen sich innerhalb weniger Wochen messen. Verlässliche Schlüsse brauchen genug Traffic, kleinere Shops brauchen daher längere Testzeiträume. Keine seriöse Agentur kann eine bestimmte Steigerung versprechen."),
("Brauche ich viel Traffic, damit CRO funktioniert?", "Mehr Traffic macht Tests schneller, aber viele Maßnahmen beheben offensichtliche Bedienprobleme und helfen in jeder Größe. Shops mit wenig Traffic konzentrieren sich auf klare Verbesserungen statt auf A/B-Tests."),
("Können Sie zuerst meinen Shop prüfen?", "Ja. Senden Sie den Link zu Ihrem Shop über die Kontaktseite und beschreiben Sie, was verbessert werden soll. Der Audit zeigt, wo wir anfangen würden."),
],
"related": [],
},
{
"slug": "meta-google-werbung-shopify",
"en_twin": "services/meta-ads-for-shopify/",
"nav": "Meta-, Google- & TikTok-Werbung",
"title": "Meta-, Google- und TikTok-Werbung für Shopify-Shops",
"stitle": "Shopify Marketing Agentur: Meta, Google & TikTok Ads | Moses Mastery",
"h1": "Shopify Marketing Agentur: Meta-, Google- und TikTok-Werbung für Ihren Shop",
"desc": "Meta- (Facebook, Instagram) und Google-Kampagnen für Shopify mit Tracking, Kreation, Retargeting und Reporting. Ab 2.000 US-Dollar pro Monat.",
"lead": "Werbung funktioniert, wenn Shop, Tracking und Kreation dafür bereit sind. Wir richten Meta-, Google- und TikTok-Kampagnen für Shopify-Shops ein und betreue sie, damit Ihr Budget dorthin fließt, wo wirklich verkauft wird.",
"sections": [
("Das ist enthalten", """<ul><li><strong>Erst das Tracking</strong>: Meta-Pixel und Conversions API, Google-Tags und Kauf-Tracking, geprüft, bevor Geld ausgegeben wird.</li>
<li><strong>Kampagnenstruktur</strong>: Neukunden-, Retargeting- und Produktkatalog-Kampagnen.</li>
<li><strong>Kreativ-Konzept</strong>: Briefings und Testpläne für Bilder und Video, denn die Kreation ist bei Meta der größte Hebel.</li>
<li><strong>Retargeting-Funnels</strong>: Besucher erreichen, die Produkte angesehen oder in den Warenkorb gelegt haben.</li>
<li><strong>Reporting</strong>: klare Monatszahlen zu Ausgaben, Umsatz, Kosten pro Kauf und nächsten Schritten.</li></ul>"""),
("Bevor Sie Geld für Werbung ausgeben", "<p>Werbung schickt Besucher in Ihren Shop, deshalb verbrennt eine schwache Produktseite oder ein langsamer Shop Geld. Wir prüfen daher meist zuerst die Conversion-Grundlagen. Der <a href=\"{p}blog/meta-ads-for-shopify-stores/\">Leitfaden zu Einrichtung, Kreation und Skalierung von Meta-Werbung</a> (auf Englisch) zeigt, wie wir vorgehen.</p>"),
("Preise und Werbebudget", "<p>Growth-Marketing-Pläne beginnen bei 2.000 US-Dollar pro Monat: Launch ab 2.000 US-Dollar, Accelerate ab 6.000 US-Dollar und Elite ab 10.500 US-Dollar. Das Werbebudget zahlen Sie direkt an Meta und Google, es ist in diesen Preisen nicht enthalten. Die Pläne werden über die <a href=\"{p}de/kontakt/\">Kontaktseite</a> auf Ihren Shop und Ihre Ziele zugeschnitten angeboten.</p>"),
],
"faqs": [
("Wie viel sollte ich für Meta-Werbung bei einem Shopify-Shop ausgeben?", "Das hängt von Ihren Margen und Zielen ab. Viele Shops starten mit einem moderaten Testbudget, lernen, welche Kreation und welche Zielgruppen funktionieren, und skalieren dann. Ein Angebot nach Prüfung Ihres Shops nennt einen realistischen Rahmen."),
("Ist das Werbebudget im Preis enthalten?", "Nein. Das Werbebudget zahlen Sie direkt an Meta und Google. Die Betreuungsgebühren kommen separat dazu."),
("Betreuen Sie Meta-, Google- und TikTok-Werbung?", "Ja. Meta umfasst Facebook und Instagram, Google umfasst Suche und Shopping, einschließlich der Einrichtung des Merchant Centers."),
("Können Sie einen Return on Ad Spend versprechen?", "Nein. Ergebnisse hängen von Produkt, Angebot, Shop und Wettbewerb ab. Wir richten sauberes Tracking ein und berichten echte Zahlen, damit Entscheidungen auf Daten beruhen."),
],
"related": [],
},
{
"slug": "ki-automatisierung-shopify",
"en_twin": "services/ai-automation-for-shopify/",
"nav": "KI-Automatisierung",
"title": "KI-Automatisierung für Shopify-Shops",
"stitle": "KI-Automatisierung für Shopify-Shops | Moses Mastery",
"h1": "KI-Automatisierung, Inhalte und Chatbots für Shopify-Shops",
"desc": "KI-Automatisierung für Shopify: Workflows für Bestellungen und Support, KI-gestützte Produkttexte und Werbemittel sowie Chatbots, die Kundenfragen beantworten.",
"lead": "Die meisten Shop-Betreiber verbringen jede Woche Stunden mit wiederkehrender Arbeit: dieselben Fragen beantworten, Produkttexte schreiben, Nachfassaktionen verfolgen. Wir richten KI-Workflows ein, die diese Arbeit übernehmen, wobei ein Mensch alles prüft, was Kunden sehen.",
"sections": [
("Drei Einsatzbereiche von KI im Shop", """<ul><li><strong>KI-Automatisierung und Workflows</strong>: wiederkehrende Abläufe wie Bestell- und Support-Abläufe, Nachfassaktionen und Reporting automatisieren.</li>
<li><strong>KI-Inhalte und Kreation</strong>: Produktbeschreibungen, SEO-Inhalte und Werbemittel, mit KI entworfen und von einem Menschen bearbeitet, damit sie korrekt bleiben und zur Marke passen.</li>
<li><strong>KI-Chatbots und Assistenten</strong>: ein Shop-Assistent, der häufige Kundenfragen beantwortet und Produkte empfiehlt, mit klarem Weg zu einem Menschen.</li></ul>"""),
("Wo es am meisten hilft", "<p>Bei Shops mit vielen Produkten, die beschrieben werden müssen, mit einem stetigen Strom wiederkehrender Support-Fragen oder mit einem kleinen Team, das Nachfassaktionen von Hand erledigt. Unser Leitfaden zu <a href=\"{p}blog/ai-automation-for-shopify-stores/\">KI-Workflows für Shopify</a> (auf Englisch) nennt sieben, die sich zuerst lohnen.</p>"),
("Was Sie vor dem Start wissen sollten", "<p>KI ist ein Werkzeug, kein Ersatz für Urteilsvermögen. Texte für Kunden brauchen eine Prüfung, Produktfakten müssen aus Ihren Daten stammen, und Kunden sollten eine Person erreichen können. Wir entwerfen Workflows mit diesen Leitplanken. Projekte werden auf den Umfang zugeschnitten angeboten: <a href=\"{p}de/kontakt/\">Beschreiben Sie, was automatisiert werden soll</a>.</p>"),
],
"faqs": [
("Was lässt sich in einem Shopify-Shop mit KI automatisieren?", "Typische Beispiele sind das Beantworten wiederkehrender Support-Fragen, Entwürfe für Produktbeschreibungen und SEO-Inhalte, Varianten für Werbemittel sowie die Weiterleitung von Bestellungen und Nachfassaktionen. Am besten eignen sich wiederkehrende, regelbasierte Aufgaben."),
("Schaden KI-Produktbeschreibungen meinem SEO?", "Nicht, wenn sie korrekt, nützlich und von einem Menschen bearbeitet sind. Das Risiko sind ungeprüfte, generische Texte. Deshalb nutzen wir KI für Entwürfe und behalten einen Menschen im Prozess."),
("Kann ein Chatbot meinen Kundensupport ersetzen?", "Er kann häufige Fragen beantworten, sollte Menschen aber nicht ersetzen. Eine gute Lösung beantwortet einfache Fragen und übergibt komplexe an einen Menschen."),
("Was kostet KI-Automatisierung?", "Das hängt davon ab, was automatisiert wird und welche Werkzeuge beteiligt sind. Senden Sie eine kurze Beschreibung der Aufgabe über die Kontaktseite für ein Angebot."),
],
"related": [],
},
{
"slug": "google-merchant-center-hilfe",
"en_twin": "services/google-merchant-center-optimization/",
"nav": "Google Merchant Center",
"title": "Google Merchant Center: Einrichtung, Optimierung und Hilfe bei Sperrungen",
"stitle": "Google Merchant Center Hilfe & Einrichtung | Moses Mastery",
"h1": "Google Merchant Center: Einrichtung, Optimierung und Hilfe bei Sperrungen für Shopify-Shops",
"desc": "Google Merchant Center einrichten, Produktfeed optimieren und Hilfe bei abgelehnten Produkten oder gesperrtem Konto für Shopify-Shops. Angebot nach Prüfung Ihres Shops.",
"lead": "Das Google Merchant Center entscheidet, ob Ihre Produkte in kostenlosen Einträgen und Shopping-Anzeigen erscheinen können. Ist es schlecht eingerichtet, werden Produkte abgelehnt, Anzeigen stoppen oder das ganze Konto wird gesperrt. Wir richten es sauber ein, bereinigen den Feed und beheben die Shop-Probleme hinter den Richtlinienverstößen.",
"sections": [
("Was wir einrichten und reparieren", """<ul><li><strong>Kontoeinrichtung und Verifizierung</strong>: Unternehmensangaben, Website-Bestätigung und die Verbindung zu Ihrem Shopify-Shop.</li>
<li><strong>Qualität des Produktfeeds</strong>: Produkttitel, Beschreibungen, Bilder, Produktkennungen (etwa GTIN oder Marke, wo sie gelten), Preis und Verfügbarkeit, passend zu Ihren Produktseiten.</li>
<li><strong>Versand-, Steuer- und Rückgabeeinstellungen</strong>: im Merchant Center so eingerichtet, wie es Ihr Shop wirklich anbietet.</li>
<li><strong>Abgelehnte Produkte</strong>: das von Google gemeldete Problem lesen und an der Quelle beheben, im Feed oder auf der Seite.</li>
<li><strong>Bereitschaft für Shopping</strong>: Shop und Feed prüfen, bevor Sie Google Shopping oder Performance-Max-Kampagnen starten.</li></ul>"""),
("Google Merchant Center einrichten: die wichtigsten Schritte", """<p>Für Shopify-Shops läuft die Einrichtung in der Regel so ab:</p><ol><li><strong>Konto anlegen.</strong> Sie erstellen das Merchant-Center-Konto mit den korrekten Unternehmensangaben und Ihrer Shop-Domain.</li>
<li><strong>Shopify verbinden.</strong> Über den Vertriebskanal „Google &amp; YouTube“ verbinden Sie Shop und Konto, sodass Produktdaten automatisch übertragen werden.</li>
<li><strong>Website bestätigen und beanspruchen.</strong> Google muss sehen, dass die Domain wirklich Ihnen gehört.</li>
<li><strong>Versand, Steuern und Rückgabe hinterlegen.</strong> Die Angaben müssen mit denen auf Ihrer Website übereinstimmen.</li>
<li><strong>Produktdaten prüfen.</strong> Titel, Bilder, Preis, Verfügbarkeit und Kennungen müssen zur Produktseite passen, bevor Sie Anzeigen schalten.</li></ol><p>Wenn Sie das nicht selbst erledigen möchten, übernehmen wir die Einrichtung und prüfen das Konto danach auf Warnungen.</p>"""),
("Kontosperrungen und Richtlinienprobleme", "<p>Probleme im Merchant Center entstehen meist durch fehlende, unklare oder widersprüchliche Angaben: Kontaktdaten, Rückgabe- und Versandrichtlinien, ein Preis im Feed, der von der Seite abweicht, oder ein Checkout, der nicht vertrauenswürdig wirkt. Wir prüfen den Grund, den Google in Ihrem Konto anzeigt, beheben die Probleme in Shop und Feed und helfen Ihnen, einen klaren Antrag auf erneute Prüfung vorzubereiten. Google trifft die endgültige Entscheidung, deshalb können wir weder eine Wiederfreischaltung noch die Dauer einer Prüfung versprechen.</p>"),
("So läuft es ab", """<ol><li><strong>Prüfung.</strong> Wir sehen uns Ihr Merchant-Center-Konto, den Feed-Status und die Shop-Seiten an, die Google liest.</li>
<li><strong>Maßnahmenliste.</strong> Sie erhalten eine klare Liste, was nicht stimmt und was sich ändert.</li>
<li><strong>Umsetzung.</strong> Wir setzen die Korrekturen in Shopify und im Merchant Center um.</li>
<li><strong>Beobachtung.</strong> Wir verfolgen das Konto nach den Änderungen auf neue Warnungen.</li></ol>"""),
("Preise", "<p>Arbeiten am Merchant Center werden auf Ihren Shop zugeschnitten angeboten, denn ein Konto mit wenigen Produkten unterscheidet sich stark von einem großen Katalog. Laufende Betreuung für Google Shopping und Werbung ist Teil der <a href=\"{p}de/meta-google-werbung-shopify/\">Growth-Marketing-Pläne</a> ab 2.000 US-Dollar pro Monat (das Werbebudget zahlen Sie direkt an Google, es ist nicht enthalten). Alle Pakete im Überblick finden Sie auf der Seite <a href=\"{p}de/preise/\">Preise</a>.</p>"),
],
"faqs": [
("Was ist das Google Merchant Center?", "Im Google Merchant Center laden Sie Ihre Produktdaten hoch, damit Ihre Produkte in kostenlosen Google-Einträgen und Shopping-Anzeigen erscheinen können. Bei Shopify-Shops wird es meist über den Kanal „Google & YouTube“ verbunden."),
("Warum wurde mein Merchant-Center-Konto gesperrt?", "Häufige Ursachen sind fehlende oder unklare Unternehmens- und Kontaktangaben, Lücken bei Rückgabe- oder Versandrichtlinien, Produktdaten, die nicht zur Zielseite passen, sowie Probleme bei Checkout und Vertrauen. Der genaue Grund steht in Ihrem Konto, und ihn richtig zu beheben ist das, wobei wir helfen."),
("Können Sie garantieren, dass mein Konto wieder freigeschaltet wird?", "Nein. Google entscheidet jede Prüfung. Wir beheben die von Google gemeldeten Probleme und helfen bei der Vorbereitung des Antrags, kann aber weder ein Ergebnis noch einen Zeitrahmen versprechen."),
("Wie lege ich ein Merchant-Center-Konto an, und was kostet es?", "Sie legen das Konto kostenlos mit Ihrem Google-Konto an, hinterlegen Unternehmensangaben und Domain und verbinden danach Ihren Shopify-Shop. Kosten entstehen erst durch Werbung oder durch Hilfe bei Einrichtung und Fehlerbehebung."),
("Bieten Sie laufende Betreuung für Google Shopping an?", "Ja. Die laufende Betreuung von Merchant Center, Feed und Shopping-Kampagnen ist Teil der Growth-Marketing-Pläne. Das Werbebudget zahlen Sie direkt an Google."),
("Brauche ich das Merchant Center für Google-Shopping-Anzeigen?", "Ja. Shopping- und viele Performance-Max-Kampagnen nutzen die Produktdaten im Merchant Center, ein sauberer Feed kommt also vor jeder Werbeausgabe."),
],
"related": [],
},
{
"slug": "etsy-seo-und-shop-optimierung",
"en_twin": "services/etsy-seo-and-store-optimization/",
"nav": "Etsy SEO",
"title": "Etsy SEO und Shop-Optimierung",
"stitle": "Etsy SEO & Shop-Optimierung | Moses Mastery",
"h1": "Etsy SEO und Shop-Optimierung",
"desc": "Etsy SEO und Shop-Optimierung: Listing-Titel, Tags, Attribute, Fotos und Beschreibungen, ausgerichtet auf die Suchbegriffe der Käufer. Angebot nach Prüfung Ihres Shops.",
"lead": "Die meisten Etsy-Käufer finden Produkte über die Suche. Passen Ihre Listing-Titel, Tags und Fotos nicht zu dem, was sie eintippen, bleiben gute Produkte unsichtbar. Wir optimieren Etsy-Shops, damit jedes Listing leichter gefunden und leichter gewählt wird.",
"sections": [
("Was wir optimieren", """<ul><li><strong>Listing-Titel</strong>: die Begriffe, die ein Käufer wirklich sucht, so platziert, dass der Titel natürlich lesbar bleibt.</li>
<li><strong>Tags und Attribute</strong>: alle Tag-Plätze (bis zu 13 pro Listing) sowie die Felder für Kategorie, Attribute und Anlass nutzen, die Etsy anbietet.</li>
<li><strong>Beschreibungen</strong>: klare Angaben zu Größe, Material, Personalisierung und Versand, die Käuferfragen beantworten, bevor sie gestellt werden.</li>
<li><strong>Fotos und Vorschaubilder</strong>: Hinweise zum ersten Bild und zur Reihenfolge der weiteren, denn das Vorschaubild entscheidet die meisten Klicks.</li>
<li><strong>Shop-Seiten</strong>: Shop-Titel, Ankündigung, Über-uns-Bereich, Abschnitte und Richtlinien, damit der Shop vertrauenswürdig wirkt.</li></ul>"""),
("So läuft es ab", """<ol><li><strong>Shop-Prüfung.</strong> Wir sehen uns Ihre Listings, Kategorien, aktuellen Titel und Tags und die Wettbewerber an, die Käufer neben Ihnen sehen.</li>
<li><strong>Keyword-Recherche.</strong> Wir nutzen die Suchvorschläge von Etsy selbst und die zum jeweiligen Zeitpunkt verfügbaren Recherche-Werkzeuge und nenne nur Zahlen, die ein Werkzeug tatsächlich geliefert hat.</li>
<li><strong>Überarbeitung.</strong> Wir aktualisieren zuerst die wertvollsten Listings, danach den Rest des Shops.</li>
<li><strong>Ergebnisse prüfen.</strong> Wir kontrollieren Aufrufe, Klicks, Favoriten und Bestellungen in den Etsy-Statistiken und passen an.</li></ol>"""),
("Etsy und Ihr eigener Shop", "<p>Etsy ist gemieteter Traffic, deshalb bauen viele Verkäufer zusätzlich einen eigenen <a href=\"{p}de/shopify-agentur/\">Shopify-Shop</a> auf und gewinnen mit <a href=\"{p}de/shopify-seo-agentur/\">Shopify SEO</a> Kunden, die ihnen selbst gehören. Wir helfen bei beidem und sagen Ihnen ehrlich, wenn für Ihre Produkte das eine mehr Sinn ergibt als das andere.</p>"),
("Preise", "<p>Etsy SEO wird auf Ihren Shop zugeschnitten angeboten, abhängig von der Anzahl der Listings und dem nötigen Aufwand. Senden Sie den Link zu Ihrem Shop über die Kontaktseite, dann erhalten Sie ein Festpreis-Angebot. Alle Pakete im Überblick finden Sie auf der Seite <a href=\"{p}de/preise/\">Preise</a>.</p>"),
],
"faqs": [
("Was ist Etsy SEO?", "Etsy SEO bedeutet, Listing-Titel, Tags, Attribute, Beschreibungen und Fotos so zu verbessern, dass die Etsy-Suche Ihre Produkte mehr passenden Käufern zeigt."),
("Können Sie mehr Verkäufe auf Etsy garantieren?", "Nein. Verkäufe hängen von Produkten, Preisen, Bewertungen, Wettbewerb und Saison ab. Gute Optimierung macht Listings besser auffindbar und klickbarer, aber ein Ergebnis kann niemand versprechen."),
("Wie lange dauert es, bis Etsy SEO wirkt?", "Manche Änderungen zeigen sich innerhalb von Tagen oder Wochen bei den Aufrufen, doch die Etsy-Suche hängt auch von Verkaufshistorie und Shop-Aktivität ab, stetige Verbesserung dauert daher länger."),
("Überarbeiten Sie jedes Listing?", "Wir beginnen mit den wichtigsten Listings, etwa Bestsellern und Produkten mit dem größten Potenzial, und arbeite dann den Rest ab."),
],
"related": [],
},
{
"slug": "preise",
"en_twin": "pricing/",
"nav": "Preise",
"title": "Preise: klare Festpreis-Angebote für Shopify",
"stitle": "Shopify Agentur Preise: Festpreis-Angebote | Moses Mastery",
"h1": "Klare Preise. Festpreis-Angebot, bevor die Arbeit beginnt.",
"desc": "Moses Mastery Shopify-Pakete ab 500, 1.500 und 5.000 US-Dollar sowie Growth-Marketing-Pläne ab 2.000 US-Dollar pro Monat. Schriftlicher Umfang und Festpreis vor Arbeitsbeginn.",
"lead": "Die Store-Launch-Pakete von Moses Mastery sind Einmalprojekte ab 500 US-Dollar (Starter), 1.500 US-Dollar (Growth) und 5.000 US-Dollar (Premium). Growth-Marketing-Pläne gibt es ab 2.000 US-Dollar pro Monat, das Werbebudget zahlen Sie direkt an die Plattformen. Jedes Projekt erhält vor Arbeitsbeginn einen schriftlichen Umfang und ein Festpreis-Angebot. Wir garantieren keine Verkäufe oder Rankings.",
"sections": [
("Store-Launch-Pakete (einmalig)", "<p>Die Preise sind Ausgangspunkte in US-Dollar. Ihr Festpreis-Angebot hängt von der Anzahl der Produkte, Seiten und Funktionen ab.</p>" + '<table class="stack"><thead><tr><th>Paket</th><th>Ab</th><th>Enthalten</th><th>Nicht enthalten</th></tr></thead><tbody><tr><td data-label="Paket"><strong>Starter</strong><a class="pk-btn pk-alt" data-cta="Preise: Starter wählen" href="{p}de/kontakt/?package=Starter">Starter wählen</a></td><td data-label="Ab">500 US-Dollar</td><td data-label="Enthalten">Conversion-orientiertes Shop-Design, Produkt- und Nischenrecherche, Einrichtung des Zahlungsanbieters, Einrichtung des SSL-Zertifikats.</td><td data-label="Nicht enthalten">Premium-Design und UX-Arbeit, Mehrsprachigkeit und Mehrwährungs-Einrichtung, erweiterte individuelle Funktionen.</td></tr><tr class="rec"><td data-label="Paket"><strong>Growth</strong><span class="rec-badge">Empfohlen</span><a class="pk-btn" data-cta="Preise: Growth wählen" href="{p}de/kontakt/?package=Growth">Growth wählen</a></td><td data-label="Ab">1.500 US-Dollar</td><td data-label="Enthalten">Alles aus Starter, zusätzlich Premium-Shop-Design und UX sowie Einrichtung von Mehrsprachigkeit und mehreren Währungen.</td><td data-label="Nicht enthalten">Erweiterte individuelle Funktionen, Einrichtung von Datenschutz, AGB und Richtlinienseiten.</td></tr><tr><td data-label="Paket"><strong>Premium</strong><a class="pk-btn pk-alt" data-cta="Preise: Premium wählen" href="{p}de/kontakt/?package=Premium">Premium wählen</a></td><td data-label="Ab">5.000 US-Dollar</td><td data-label="Enthalten">Alles aus Growth, zusätzlich ein individuelles Premium-Theme mit enthaltener Lizenz, erweiterte individuelle Funktionen nach Ihrem Bedarf (zum Beispiel Bundles, Abonnements, Quizze oder App-Anbindungen), Migration von Produkten, Kunden und Bestellungen von einer anderen Plattform mit Weiterleitungen für Ihre alten URLs, technische SEO-Einrichtung, Einrichtung von Analytics und Werbe-Pixeln sowie Datenschutz, AGB und Richtlinienseiten.</td><td data-label="Nicht enthalten">Laufendes Marketing, Werbebudget, kostenpflichtige Apps und alles außerhalb des schriftlichen Umfangs.</td></tr></tbody></table>'),
("Growth-Marketing-Pläne (monatlich)", "<p>Monatspläne werden auf Ihren Shop und Ihre Ziele zugeschnitten. Das Werbebudget zahlen Sie direkt an Meta, Google und TikTok. Es ist in diesen Preisen nicht enthalten.</p>" + '<table class="stack"><thead><tr><th>Plan</th><th>Ab pro Monat</th><th>Enthalten</th></tr></thead><tbody><tr><td data-label="Plan"><strong>Launch</strong><a class="pk-btn pk-alt" data-cta="Preise: Launch wählen" href="{p}de/kontakt/?package=Launch">Launch wählen</a></td><td data-label="Ab pro Monat">2.000 US-Dollar</td><td data-label="Enthalten">Conversion-Optimierung, Content-Strategie, Suchmaschinenoptimierung, automatisierte E-Mail-Flows sowie Kampagnen auf Meta, Google und TikTok.</td></tr><tr class="rec"><td data-label="Plan"><strong>Accelerate</strong><span class="rec-badge">Empfohlen</span><a class="pk-btn" data-cta="Preise: Accelerate wählen" href="{p}de/kontakt/?package=Accelerate">Accelerate wählen</a></td><td data-label="Ab pro Monat">6.000 US-Dollar</td><td data-label="Enthalten">Alles aus Launch, zusätzlich fortgeschrittenes E-Mail-Marketing und eine Strategie für Social Proof und Bewertungen.</td></tr><tr><td data-label="Plan"><strong>Elite</strong><a class="pk-btn pk-alt" data-cta="Preise: Elite wählen" href="{p}de/kontakt/?package=Elite">Elite wählen</a></td><td data-label="Ab pro Monat">10.500 US-Dollar</td><td data-label="Enthalten">Alles aus Accelerate, zusätzlich laufende Performance-Optimierung, plattformübergreifendes Anzeigenmanagement und fortgeschrittene Retargeting-Funnels.</td></tr></tbody></table>'),
("Was Ihr Angebot beeinflusst", """<ul><li><strong>Größe des Katalogs:</strong> Anzahl der Produkte, Kollektionen und Varianten.</li>
<li><strong>Seiten und Funktionen:</strong> individuelle Abschnitte, Bundles, Abonnements, Quizze oder Anbindungen.</li>
<li><strong>Märkte:</strong> zusätzliche Sprachen, Währungen, Steuern und Versandzonen.</li>
<li><strong>Migration:</strong> Umzug von Produkten, Kunden und Bestellungen von einer anderen Plattform und Weiterleitung alter URLs.</li>
<li><strong>Bereitschaft der Inhalte:</strong> ob Fotos, Produktangaben und Texte fertig sind oder noch Arbeit brauchen.</li>
<li><strong>Termin:</strong> ein enger Starttermin kann begrenzen, was möglich ist.</li></ul>"""),
("So laufen Zahlung und Zugang ab", """<ol><li><strong>Schriftlicher Umfang.</strong> Sie senden uns Ihren Shop-Link und Ihre Ziele. Wir antworten mit einem schriftlichen Umfang und einem Festpreis-Angebot.</li>
<li><strong>Zahlung vor Arbeitsbeginn.</strong> Wir beginnen, nachdem Sie den Umfang angenommen und die erste Zahlung geleistet haben.</li>
<li><strong>Korrekturrunden wie vereinbart.</strong> Die Zahl der Korrekturrunden steht in Ihrem Umfang.</li>
<li><strong>Collaborator-Zugang.</strong> Sie geben uns Zugang über eine Shopify-Collaborator-Anfrage, Ihr Login bleibt also bei Ihnen.</li>
<li><strong>Teilen Sie nie Passwörter.</strong> Wir brauchen Ihre Passwörter nie. Wenn jemand in unserem Namen eines verlangt, senden Sie es nicht.</li></ol>"""),
("Audits", "<p>Der <a href=\"{p}audit.html\">kostenlose Shop-Scan</a> (Seite auf Englisch) prüft Geschwindigkeit, mobile Darstellung, SEO-Grundlagen und Vertrauenssignale, ohne Anmeldung. Wenn Sie möchten, dass ein Mensch Ihren Shop prüft, wählen Sie das <a href=\"{p}services/shopify-conversion-rate-optimization/\">Shopify CRO-Audit</a> (Seite auf Englisch).</p><p><strong>" + AUDIT_LINE_DE + "</strong> Eventuelle Korrekturen werden separat angeboten.</p><p>" + CREDIT_DE + "</p>"),
],
"faqs": [
("Was verlangt ein Shopify Designer?", "Unsere einmaligen Store-Pakete beginnen bei 500 US-Dollar (Starter), 1.500 US-Dollar (Growth) und 5.000 US-Dollar (Premium). Der endgültige Preis hängt von der Anzahl der Produkte, Seiten und Funktionen ab, und Sie erhalten ihn als schriftliches Festpreis-Angebot, bevor die Arbeit beginnt."),
("Bieten Sie Ratenzahlung an?", "Die Zahlungsbedingungen stehen vor Arbeitsbeginn in Ihrem Umfang. Wenn Sie ein größeres Projekt in Etappen aufteilen möchten, sagen Sie es bei der Angebotsanfrage, dann bestätigen wir schriftlich, was möglich ist."),
("Was ist im Preis nicht enthalten?", "Ihr Shopify-Tarif, die Domain, kostenpflichtige Apps, eine kostenpflichtige Theme-Lizenz bei Starter und Growth (das Premium-Paket enthält eine), Produktfotografie und Werbebudget zahlen Sie direkt an den jeweiligen Anbieter. Alles außerhalb des schriftlichen Umfangs wird vor der Umsetzung separat angeboten."),
("Wie schnell können wir starten?", "Sobald Sie den schriftlichen Umfang annehmen und die erste Zahlung geleistet ist, bestätigen wir schriftlich einen Starttermin. Er hängt von unserer aktuellen Auslastung ab und davon, wie weit Produkte, Bilder und Texte bei Ihnen vorbereitet sind."),
("Was, wenn ich nur ein Audit brauche?", "Beginnen Sie mit dem kostenlosen Shop-Scan, der keine Anmeldung braucht. Wenn Sie eine persönliche Prüfung Ihres Shops möchten: " + AUDIT_LINE_DE + " Korrekturen werden separat angeboten. " + CREDIT_DE),
("Garantieren Sie Verkäufe oder Rankings?", "Nein. Niemand kann Verkäufe oder Suchrankings ehrlich versprechen. Wir vereinbaren die Arbeit schriftlich, setzen sie sauber um und berichten echte Zahlen."),
],
"related": [],
},
{
"slug": "unser-vorgehen",
"en_twin": "approach.html",
"nav": "Unser Vorgehen",
"title": "Unser Vorgehen: So läuft ein Shopify-Projekt bei Moses Mastery",
"stitle": "Unser Vorgehen: Audit, Festpreis, Umsetzung | Moses Mastery",
"h1": "Unser Vorgehen: Jeder Shop ist anders, der Ablauf bleibt gleich.",
"desc": "So arbeiten wir: Audit, schriftliches Festpreis-Angebot, Umsetzung, Launch mit Tracking und laufendes Wachstum. Ehrlicher Umfang, keine erfundenen Zahlen.",
"lead": "Wir finden zuerst heraus, was Ihren Shop tatsächlich ausbremst, beheben die größten Punkte zuerst und messen, was sich verändert hat. Hier sehen Sie, wie ein Projekt von der ersten Nachricht bis zum ersten Ergebnisbericht abläuft.",
"sections": [
("1. Audit: Wir schauen hin, bevor wir etwas anfassen", "<p>Wir prüfen Ihren Shop, Ihren Traffic und Ihre Zahlen, um zu sehen, wo Besucher abspringen und warum. Sie können mit dem <a href=\"{p}audit.html\">kostenlosen Store-Scan</a> (Seite auf Englisch) beginnen, der Geschwindigkeit und häufige Probleme prüft. Danach gehen wir in einem Gespräch tiefer. Am Ende erhalten Sie eine kurze Liste, was wir zuerst ändern würden und warum.</p>"),
("2. Angebot: klarer Umfang, Festpreis", "<p>Umfang, Leistungen, Zeitplan und Preis legen wir schriftlich fest, bevor die Arbeit beginnt. Werbebudget zahlen Sie direkt an die Werbeplattform, es steckt nie versteckt in unserem Honorar. Die Einzelheiten stehen in unseren Bedingungen und der Rückerstattungsrichtlinie (beide auf Englisch).</p>"),
("3. Umsetzung: Wir gestalten und verbessern den Shop", "<p>Wir arbeiten zuerst an dem, was den Umsatz beeinflusst: Produktseiten, Kollektionsseiten, Warenkorb und Checkout, mobile Darstellung und Ladegeschwindigkeit. Den Zugang geben Sie uns über die Collaborator- oder Mitarbeiter-Einladung der jeweiligen Plattform, nie über ein geteiltes Passwort. Je nach Projekt ist das <a href=\"{p}de/shopify-agentur/\">Shopify Webdesign</a>, <a href=\"{p}de/shopify-conversion-optimierung/\">Conversion-Optimierung</a> oder <a href=\"{p}de/shopify-seo-agentur/\">Shopify SEO</a>.</p>"),
("4. Launch: Wir veröffentlichen und richten Tracking ein", "<p>Wir veröffentlichen die Änderungen sorgfältig, prüfen sie auf echten Smartphones und Desktops und richten Tracking ein, damit sich jede Änderung messen lässt. Nichts geht live, was wir nicht getestet haben.</p>"),
("5. Wachstum: Werbung, Tests und Berichte", "<p>Sobald der Shop gut konvertiert, können wir Meta-, Google- und TikTok-Werbung schalten und weitere Verbesserungen testen. Sie erhalten verständliche Berichte darüber, was wir geändert haben, was die Zahlen zeigen und was wir als Nächstes vorhaben.</p>"),
("Was Sie von uns erwarten können", """<ul><li><strong>Ehrlicher Umfang:</strong> Wir sagen Ihnen, wenn etwas nicht hilft, und verkaufen keine Arbeit, die Sie nicht brauchen.</li>
<li><strong>Keine erfundenen Zahlen:</strong> Wir versprechen keinen bestimmten Umsatzanstieg, keine Rankings und keinen Werbe-Ertrag, denn Ergebnisse hängen von Produkt, Preis, Traffic und Markt ab.</li>
<li><strong>Klare Kommunikation:</strong> ein fester Ansprechpartner und regelmäßige Updates. Wir arbeiten remote mit Marken weltweit, darunter USA, Großbritannien, Kanada, Deutschland, Australien und weitere.</li>
<li><strong>Das Ergebnis gehört Ihnen:</strong> Sobald ein Projekt vollständig bezahlt ist, gehören Ihnen die für Sie erstellten Arbeitsergebnisse.</li></ul>"""),
],
"faqs": [
("Wie läuft ein Projekt bei Ihnen ab?", "Audit, schriftliches Festpreis-Angebot, Umsetzung, Launch mit Tracking und danach auf Wunsch laufendes Wachstum mit Werbung, Tests und Berichten."),
("Brauchen Sie mein Shopify-Passwort?", "Nein. Wir brauchen nie Ihre Passwörter. Sie geben uns Zugang über eine Collaborator-Anfrage, Ihr Login bleibt bei Ihnen."),
("Garantieren Sie Verkäufe oder Rankings?", "Nein. Niemand kann Verkäufe oder Suchrankings ehrlich versprechen. Wir vereinbaren die Arbeit schriftlich, setzen sie sauber um und berichten echte Zahlen."),
],
"related": [],
},
{
"slug": "fallstudien",
"en_twin": "case-studies/",
"nav": "Fallstudien",
"title": "Shopify-Fallstudien: Wo Shops starteten und was wir getan haben",
"stitle": "Shopify Fallstudien: echte Projekte | Moses Mastery",
"h1": "Shopify-Fallstudien: Ausgangslage und unsere Arbeit",
"desc": "Fallstudien von Moses Mastery: Umzug von eBay zu Shopify, Redesign und Werbung für Supplement-Marken, neuer Auftritt für einen australischen Western-Shop. Ohne erfundene Zahlen.",
"lead": "Hier sehen Sie, wo jeder Shop gestartet ist und welche Arbeit wir daran geleistet haben. Umsatzzahlen lassen wir weg, denn wir veröffentlichen nur Zahlen, die ein Kunde freigegeben hat. Die Fallstudien selbst sind auf Englisch.",
"sections": [
("NutritionGo (Vereinigtes Königreich)", "<p><strong>Umzug einer britischen Supplement-Marke von eBay zu Shopify.</strong> Die Marke verkaufte nur über eBay. Wir haben sie in einen eigenen Shop überführt und danach Vertriebskanäle, Werbung und automatische E-Mails eingerichtet. <a href=\"{p}case-studies/nutritiongo/\" hreflang=\"en\" lang=\"en\">Fallstudie lesen (Englisch)</a></p>"),
("Prince Supplements (Vereinigtes Königreich)", "<p><strong>Shopify-Redesign und Werbung für eine britische Supplement-Marke.</strong> Ein komplettes Shop-Redesign, 16 neue Produkte und Arbeit an Meta- und TikTok-Werbung. <a href=\"{p}case-studies/prince-supplements/\" hreflang=\"en\" lang=\"en\">Fallstudie lesen (Englisch)</a></p>"),
("SJK Country Clothing Co (Australien)", "<p><strong>Neuer Auftritt und Social Media für einen australischen Western-Shop.</strong> Ein hochwertiges Theme, mehr Produkte, Conversion-Arbeit und Social-Media-Betreuung. <a href=\"{p}case-studies/australian-store-redesign/\" hreflang=\"en\" lang=\"en\">Fallstudie lesen (Englisch)</a></p>"),
("Ähnliches vor?", "<p>Senden Sie uns Ihren Shop-Link, dann sagen wir Ihnen, was wir zuerst ändern würden, mit Festpreis-Angebot. Sehen Sie sich auch unsere <a href=\"{p}de/projekte/\">Projekte</a> an.</p>"),
],
"faqs": [
("Warum zeigen Sie keine Umsatzzahlen?", "Wir veröffentlichen nur Zahlen, die ein Kunde ausdrücklich freigegeben hat. Alles andere bleibt privat, und wir erfinden nichts."),
("Sind die Kunden mit der Veröffentlichung einverstanden?", "Wir führen nur Projekte auf, bei denen die Veröffentlichung abgestimmt ist. Fragen zu einzelnen Projekten beantworten wir gern direkt."),
],
"related": [],
},
{
"slug": "shopify-migration",
"en_twin": "services/website-migration/",
"nav": "Shopify Migration",
"title": "Shopify Migration: Ihren Online-Shop sicher umziehen",
"stitle": "Shopify Migration: Shop-Umzug mit Weiterleitungen | Moses Mastery",
"h1": "Shopify Migration: Ihr Shop zieht um, Ihre Produkte, Kunden und Adressen kommen mit",
"desc": "Wir ziehen Online-Shops und Websites zu Shopify um: Produkte, Kunden, Inhalte und 301-Weiterleitungen. Festpreis-Angebot vor Arbeitsbeginn, keine Garantie für Rankings.",
"lead": "Wir migrieren Online-Shops und Websites zu Shopify. Ihre Produkte, Kunden, Inhalte und alten Adressen ziehen in den neuen Shop, das Design wird auf Shopify neu aufgebaut und der Checkout wird vor dem Livegang getestet.",
"sections": [
("Von welcher Plattform kommen Sie?", "<p>Jede Plattform hat eigene Stolperstellen. Alle Plattformseiten gibt es auch auf Deutsch. Sie zeigen, was umzieht, wo besondere Sorgfalt nötig ist und wie Ihre alten Adressen weitergeleitet werden.</p><ul><li><a href=\"{p}de/wix-zu-shopify-migration/\">Wix zu Shopify</a></li><li><a href=\"{p}de/squarespace-zu-shopify-migration/\">Squarespace zu Shopify</a></li><li><a href=\"{p}de/webflow-zu-shopify-migration/\">Webflow zu Shopify</a></li><li><a href=\"{p}de/woocommerce-zu-shopify-migration/\">WooCommerce zu Shopify</a></li><li><a href=\"{p}de/wordpress-zu-shopify-migration/\">WordPress zu Shopify</a></li><li><a href=\"{p}de/magento-zu-shopify-migration/\">Magento zu Shopify</a></li><li><a href=\"{p}de/prestashop-zu-shopify-migration/\">PrestaShop zu Shopify</a></li><li><a href=\"{p}de/shopware-zu-shopify-migration/\">Shopware zu Shopify</a></li><li><a href=\"{p}de/opencart-zu-shopify-migration/\">OpenCart zu Shopify</a></li><li><a href=\"{p}de/bigcommerce-zu-shopify-migration/\">BigCommerce zu Shopify</a></li><li><a href=\"{p}de/square-zu-shopify-migration/\">Square zu Shopify</a></li><li><a href=\"{p}de/ebay-zu-shopify-migration/\">eBay zu Shopify</a></li><li><a href=\"{p}de/shopify-zu-shopify-migration/\">Shopify zu Shopify</a></li></ul>"),
("Was jede Migration enthält", """<ul><li><strong>Shop-Audit:</strong> was Sie verkaufen, was Umsatz bringt, welche Apps und Anbindungen Sie nutzen.</li>
<li><strong>Datenumzug:</strong> Produkte, Varianten, Bilder, Kollektionen, Kunden, frühere Bestellungen soweit möglich, Seiten und Blogbeiträge.</li>
<li><strong>Design auf Shopify:</strong> ein auf Ihre Marke abgestimmtes Theme, auf Smartphones geprüft.</li>
<li><strong>Weiterleitungen und SEO:</strong> alte Adressen werden per 301-Weiterleitung auf neue abgebildet, Seitentitel und Beschreibungen werden übernommen.</li>
<li><strong>Zahlung, Versand und Steuern:</strong> eingerichtet und getestet.</li>
<li><strong>Livegang und Nachbetreuung:</strong> ein geplanter Domain-Wechsel und Korrekturen in den ersten Wochen.</li></ul>"""),
("So läuft eine Migration ab", """<ol><li><strong>Audit.</strong> Wir prüfen Produkte, URLs, Apps, Anbindungen, Traffic-Quellen und was tatsächlich Umsatz bringt.</li>
<li><strong>Plan und Angebot.</strong> Sie erhalten ein schriftliches Festpreis-Angebot: was umzieht, was neu gebaut wird und was entfällt.</li>
<li><strong>Aufbau auf Shopify.</strong> Theme, Produkte, Kollektionen, Seiten, Zahlung, Versand und Steuern, auf Smartphones geprüft.</li>
<li><strong>Datenumzug.</strong> Produkte, Kunden, Bestellungen und Inhalte werden in Etappen importiert, nach jeder Etappe prüfen wir Mengen und Stichproben.</li>
<li><strong>Weiterleitungen und SEO.</strong> Wir ordnen alte Adressen neuen zu, übernehmen Titel und Beschreibungen und laden die Weiterleitungen in Shopify.</li>
<li><strong>Test und Livegang.</strong> Checkout, E-Mails, Tracking und Geschwindigkeit werden getestet, dann wird die Domain zu einem geplanten Zeitpunkt umgestellt.</li>
<li><strong>Nach dem Livegang.</strong> Wir beobachten Fehler und Suchdaten in den ersten Wochen und beheben, was auftaucht.</li></ol>"""),
("Was sich nicht übertragen lässt", """<ul><li><strong>Kundenpasswörter.</strong> Kunden vergeben nach dem Livegang ein neues Passwort.</li>
<li><strong>Ihr altes Design.</strong> Es wird auf einem Shopify-Theme neu aufgebaut.</li>
<li><strong>Plugin- oder App-Funktionen,</strong> die Shopify nicht auf dieselbe Weise bietet. Sie werden durch Apps oder eine einfachere Lösung ersetzt, und wir listen sie vor dem Angebot auf.</li></ul><p>Rankings können sich nach jeder Migration einige Wochen bewegen. Wir schützen sie mit Weiterleitungen und übernommenen Metadaten, garantieren aber weder Rankings noch Umsatz.</p>"""),
("Preis und Zeitplan", "<p>Jede Migration wird nach der Prüfung Ihres Shops angeboten. Der Preis hängt von der Zahl der Produkte, vom Umfang des Design-Neubaus, von Sprachen und Apps ab. Sie erhalten ein schriftliches Festpreis-Angebot vor Arbeitsbeginn. Mehr dazu auf unserer <a href=\"{p}de/preise/\">Preisseite</a>.</p>"),
],
"faqs": [
("Welche Plattformen migrieren Sie zu Shopify?", "Wix, Squarespace, Webflow, WooCommerce, WordPress, Magento, PrestaShop, Shopware, OpenCart, BigCommerce, Square, eBay und andere Shopify-Shops. Steht Ihre Plattform nicht dabei, senden Sie uns den Link, und wir sagen Ihnen, was möglich ist."),
("Geht mein Shop während der Migration offline?", "Nein. Der neue Shop wird aufgebaut und getestet, während der alte weiter verkauft. Nur der letzte Domain-Wechsel braucht ein kurzes, geplantes Zeitfenster."),
("Verliere ich meine Suchmaschinen-Rankings?", "Rankings können sich nach jeder Migration einige Wochen bewegen. Wir behalten Titel, Beschreibungen und Inhalte bei, leiten jede wichtige alte Adresse weiter und prüfen nach dem Livegang die Suchdaten. Garantieren kann das niemand."),
("Können sich Kunden mit ihrem alten Passwort anmelden?", "Nein. Shopify kann keine Passwörter importieren. Kunden werden eingeladen, ein neues zu vergeben."),
("Was kostet eine Migration?", "Sie erhalten nach der Prüfung Ihres Shops ein Festpreis-Angebot. Was den Preis beeinflusst, steht auf der Preisseite."),
("Können Sie das Design beim Umzug verbessern?", "Ja. Das Design wird auf Shopify ohnehin neu aufgebaut, daher ist es der beste Moment, Produktseiten, Navigation und mobile Darstellung zu verbessern."),
],
"related": [],
},
]

# ---------- German platform migration pages (generated from compact data) ----------
def _mig(k, n, why, care, urls, faq_extra, hosted_note=None):
    rows = "".join("<tr><td>%s</td><td>%s</td></tr>" % (a, b) for a, b in urls)
    care_html = "<ul>" + "".join("<li><strong>%s.</strong> %s</li>" % (a, b if b.endswith(".") else b + ".") for a, b in care) + "</ul>"
    return {
    "slug": k + "-zu-shopify-migration",
    "en_twin": "services/%s-to-shopify-migration/" % k,
    "nav": "%s zu Shopify" % n,
    "title": "%s zu Shopify Migration: Shop-Umzug mit Weiterleitungen" % n,
    "stitle": "%s zu Shopify Migration | Moses Mastery" % n,
    "h1": "%s zu Shopify migrieren, ohne Produkte, Kunden und Suchtraffic zu verlieren" % n,
    "desc": "%s zu Shopify: Produkte, Kunden und Inhalte ziehen um, alte Adressen werden per 301 weitergeleitet, der Checkout wird vor dem Livegang getestet. Festpreis-Angebot, keine Ranking-Garantie." % n,
    "lead": "Der Umzug von %s zu Shopify sollte nicht bedeuten, Produkte, Kunden oder Suchtraffic zu verlieren. Wir ziehen Ihren Katalog und Ihre Inhalte um, bauen das Design auf Shopify neu auf, leiten Ihre alten Adressen weiter und testen den Checkout, bevor die Domain umgestellt wird." % n,
    "sections": [
    ("Warum Shops von %s zu Shopify wechseln" % n, "<p>%s</p><p>Eine Migration ist ein guter Zeitpunkt, um zu beheben, was den Shop bisher ausgebremst hat. Wir planen sie so, dass Produkte, Inhalte und Sichtbarkeit in der Suche mitziehen, und sagen Ihnen früh, was nicht umziehen kann.</p>" % why),
    ("Was wir bei der Migration von %s zu Shopify umziehen" % n, """<ul><li>Produkte, Varianten, Bilder und Preise</li><li>Kollektionen oder Kategorien</li><li>Kunden (als Datensätze, Passwörter lassen sich nicht übertragen)</li><li>Frühere Bestellungen, soweit Ihre Plattform sie exportieren kann</li><li>Blogbeiträge und Seiten mit Titeln und Beschreibungen</li><li>Eine vollständige Liste von Weiterleitungen von alten zu neuen Adressen</li></ul>"""),
    ("Wo bei %s besondere Sorgfalt nötig ist" % n, care_html),
    ("Alte Adressen und Weiterleitungen", "<p>Shopify nutzt feste Adressmuster wie /products/, /collections/, /pages/ und /blogs/. Ihre alten Adressen werden per dauerhafter (301) Weiterleitung darauf abgebildet, damit alte Links und Suchergebnisse weiter auf die richtige Seite führen. Typische Muster sehen so aus, die echten Adressen bestätigen wir durch einen Crawl Ihres Live-Shops:</p>"
        '<table class="stack"><thead><tr><th>Alte Adresse (typisch)</th><th>Neue Shopify-Adresse</th></tr></thead><tbody>' + rows + "</tbody></table>"
        "<p>Rankings können sich nach jeder Migration einige Wochen bewegen, deshalb prüfen wir nach dem Livegang die Suchdaten. Wir versprechen kein Ranking.</p>"),
    ("So läuft die Migration ab", """<ol><li><strong>Audit.</strong> Wir prüfen Produkte, URLs, Apps, Anbindungen, Traffic-Quellen und was tatsächlich Umsatz bringt.</li>
<li><strong>Plan und Angebot.</strong> Sie erhalten ein schriftliches Festpreis-Angebot: was umzieht, was neu gebaut wird und was entfällt.</li>
<li><strong>Aufbau auf Shopify.</strong> Theme, Produkte, Kollektionen, Seiten, Zahlung, Versand und Steuern, auf Smartphones geprüft.</li>
<li><strong>Datenumzug.</strong> Import in Etappen, nach jeder Etappe prüfen wir Mengen und Stichproben.</li>
<li><strong>Weiterleitungen und SEO.</strong> Alte Adressen werden neuen zugeordnet, Titel und Beschreibungen übernommen und die Weiterleitungen in Shopify geladen.</li>
<li><strong>Test und Livegang.</strong> Checkout, E-Mails, Tracking und Geschwindigkeit werden getestet, dann wird die Domain zu einem geplanten Zeitpunkt umgestellt.</li>
<li><strong>Nach dem Livegang.</strong> Wir beobachten Fehler und Suchdaten in den ersten Wochen und beheben, was auftaucht.</li></ol>"""),
    ("Zeitplan und Preis", "<p>Zeitplan und Preis hängen von der Zahl der Produkte, vom Umfang des Design-Neubaus, von der Zahl der Sprachen und von den Apps ab, auf die Sie sich verlassen. Beides erhalten Sie in einem schriftlichen Festpreis-Angebot vor Arbeitsbeginn. Wie unsere Preise funktionieren, steht auf der <a href=\"{p}de/preise/\">Preisseite</a>.</p>"),
    ("Was eine Migration nicht leisten kann", """<ul><li>Kundenpasswörter lassen sich nicht zu Shopify übertragen. Kunden vergeben nach dem Livegang ein neues Passwort.</li><li>Ihr altes Design wird nicht kopiert. Der neue Shop entsteht auf einem Shopify-Theme.</li><li>Niemand kann Rankings oder Umsatz nach einem Umzug garantieren.</li></ul><p>Mehr zum Ablauf finden Sie auf der Seite <a href=\"{p}de/shopify-migration/\">Shopify Migration</a>.</p>"""),
    ],
    "faqs": [
    ("Wie lange dauert die Migration von %s zu Shopify?" % n, "Das hängt von der Größe des Katalogs, vom Umfang des Design-Neubaus und von Ihren Apps ab. Den Zeitplan bestätigen wir in Ihrem schriftlichen Angebot, nachdem wir Ihren Shop geprüft haben."),
    ("Verliere ich meine Google-Rankings, wenn ich %s verlasse?" % n, "Rankings können sich nach jeder Migration einige Wochen bewegen. Wir senken das Risiko, indem wir Seitentitel, Beschreibungen und Inhalte beibehalten und jede wichtige alte Adresse weiterleiten. Rankings garantieren wir nicht."),
    ("Lassen sich Kunden und frühere Bestellungen übertragen?", "Kunden und frühere Bestellungen lassen sich in der Regel als Datensätze importieren. Passwörter lassen sich nicht übertragen, Kunden vergeben beim ersten Login ein neues."),
    faq_extra,
    ("Was kostet das?", "Sie erhalten nach der Prüfung Ihres Shops ein Festpreis-Angebot. Der Preis hängt von Katalog, Design-Arbeit, Sprachen und Apps ab. Wie Angebote funktionieren, steht auf der Preisseite."),
    ],
    "related": [],
    }

DE_PAGES += [
_mig("woocommerce", "WooCommerce",
  "Inhaber wechseln meist von WooCommerce, um Hosting, Plugin-Updates, Sicherheit und Geschwindigkeit nicht mehr selbst verwalten zu müssen, und um Checkout, Zahlungen und Apps in einer gehosteten Plattform zu haben.",
  [("Variable Produkte", "WooCommerce-Attribute werden zu Shopify-Varianten. Shopify erlaubt bis zu drei Optionen pro Produkt, Produkte mit mehr Attributen brauchen daher einen Plan"),
   ("Plugins werden zu Apps", "Abonnements, Buchungen, Mitgliedschaften und eigene Felder hängen an Plugins. Wir listen jedes Plugin auf und ersetzen es durch eine Shopify-Funktion oder App"),
   ("Kunden und Bestellungen", "Kunden und frühere Bestellungen lassen sich als Datensätze importieren. Passwörter lassen sich nicht übertragen, Kunden vergeben nach dem Livegang ein neues"),
   ("Eigene Felder", "Felder aus Plugins wie ACF werden, wenn sie noch gebraucht werden, zu Shopify-Metafeldern")],
  [("/product/produktname/", "/products/produktname"), ("/product-category/kategoriename/", "/collections/kategoriename"), ("/beitragstitel/", "/blogs/news/beitragstitel"), ("/cart/ und /checkout/", "Shopify-Warenkorb und -Checkout (keine Weiterleitung nötig)")],
  ("Wird mein WordPress-Blog mit meinem WooCommerce-Shop umgezogen?", "Das ist möglich. Beiträge können in den Shopify-Blog ziehen, oder der Blog bleibt unter einer eigenen Adresse auf WordPress. Wir empfehlen die Variante, die Ihren Suchtraffic am besten schützt.")),
_mig("wix", "Wix",
  "Inhaber wechseln meist von Wix, wenn der Shop über das hinauswächst, wofür ein Website-Baukasten gedacht ist: mehr Produkte, mehr Marketing-Werkzeuge, mehr Vertriebskanäle oder ein Checkout, den sie besser kontrollieren wollen.",
  [("Das Design lässt sich nicht übertragen", "Wix-Layouts lassen sich nicht exportieren. Der Shop wird auf einem Shopify-Theme neu aufgebaut, das ist auch der Moment, das Design zu verbessern"),
   ("Produkte kommen aus einer CSV", "Wix Stores exportiert Produkte als CSV-Datei. Wir bereinigen sie, ordnen Optionen den Shopify-Varianten zu und laden Bilder neu hoch"),
   ("Wix-Apps und Extras", "Wix Bookings, Members und ähnliche Funktionen haben kein Eins-zu-eins-Gegenstück. Wir ersetzen sie durch Shopify-Apps oder eine einfachere Lösung"),
   ("Blog und Seiten", "Blogbeiträge und Seiten werden getrennt von den Produkten umgezogen, daher führen wir ihre Titel, Beschreibungen und URLs in einer Weiterleitungsliste")],
  [("/product-page/produktname", "/products/produktname"), ("/category/kategoriename", "/collections/kategoriename"), ("/post/beitragstitel", "/blogs/news/beitragstitel"), ("/about-us", "/pages/about-us")],
  ("Kann ich meine Domain behalten, wenn sie bei Wix registriert ist?", "Ja. Sie können die Domain bei Wix lassen und auf Shopify zeigen lassen oder sie zu einem anderen Anbieter umziehen. Wir planen den Wechsel so, dass der alte Shop online bleibt, bis der neue bereit ist.")),
_mig("squarespace", "Squarespace",
  "Inhaber wechseln meist von Squarespace, wenn sie ein größeres App-Angebot, mehr Kontrolle über Produkte und Varianten oder Vertriebskanäle wie TikTok Shop und Google Merchant Center an einer Stelle verwalten wollen.",
  [("Produkte aus CSV", "Squarespace exportiert Produkte als CSV-Datei. Varianten und Optionen werden auf die Shopify-Struktur umgestellt"),
   ("Blogbeiträge", "Squarespace exportiert Blog-Inhalte als XML-Datei. Wir wandeln Beiträge in den Shopify-Blog um und behalten die ursprünglichen Veröffentlichungsdaten, soweit möglich"),
   ("Mitgliedschaften und digitale Produkte", "Mitgliederbereiche und manche Setups für digitale Produkte funktionieren auf Shopify anders und werden mit Apps neu gebaut, deshalb klären wir sie früh"),
   ("Design", "Squarespace-Templates ziehen nicht um. Der Shop entsteht auf einem Shopify-Theme mit Ihrem Branding")],
  [("/shop/p/produktname", "/products/produktname"), ("/shop/c/kategoriename", "/collections/kategoriename"), ("/blog/beitragstitel", "/blogs/news/beitragstitel"), ("/about", "/pages/about")],
  ("Können Produkte, Blog und E-Mail-Abläufe von Squarespace gemeinsam umziehen?", "Ja, in getrennten Schritten. Produkte und Blogbeiträge werden importiert, Willkommens- und Bestell-E-Mails werden in Shopify oder Ihrem E-Mail-Tool neu aufgebaut.")),
_mig("magento", "Magento",
  "Inhaber wechseln meist von Magento, um Entwicklungs- und Hosting-Aufwand zu senken und für Routineänderungen und Updates nicht mehr von einem Entwickler abhängig zu sein.",
  [("Große Kataloge", "Magento-Kataloge können groß und komplex sein. Wir importieren in Etappen und prüfen nach jeder Etappe die Mengen bei Produkten, Varianten und Bildern"),
   ("Eigene Attribute", "Magento-Attribute werden zu Shopify-Produktfeldern oder Metafeldern. Wir entscheiden, welche für Filter gebraucht werden und welche entfallen können"),
   ("Store Views und Sprachen", "Mehrere Store Views, Währungen und Sprachen planen wir mit Shopify Markets und Übersetzungs-Apps"),
   ("Kundengruppen und Preisregeln", "Preise für Kundengruppen und komplexe Regeln ziehen nicht eins zu eins um. Wir klären vor dem Angebot, wie Shopify sie abbildet")],
  [("/produktname.html", "/products/produktname"), ("/kategoriename.html", "/collections/kategoriename"), ("/blog/beitragstitel", "/blogs/news/beitragstitel"), ("/customer/account", "/account")],
  ("Kann ein großer Magento-Katalog zu Shopify umziehen?", "Ja. Große Kataloge werden in Paketen umgezogen und nach jedem Paket geprüft. Die Hauptarbeit liegt darin, Attribute zu bereinigen und zu entscheiden, welche Daten Sie noch brauchen.")),
]

DE_PAGES += [
_mig("wordpress", "WordPress",
  "Inhaber wechseln meist von einer WordPress-Seite zu Shopify, wenn der Online-Verkauf zum Hauptziel geworden ist und sie weniger Plugins pflegen wollen, mit eingebautem Checkout, Produktseiten und Marketing-Werkzeugen.",
  [("Beiträge und Seiten", "Blogbeiträge, Seiten und ihre Titel und Beschreibungen ziehen zu Shopify um. Kategorien werden zu Tags, weil der Shopify-Blog einfacher aufgebaut ist"),
   ("SEO-Plugin-Daten", "Titel und Beschreibungen aus Plugins wie Yoast oder Rank Math werden exportiert und in Shopify eingetragen, damit Ihre Suchsnippets gleich bleiben"),
   ("Plugin-Funktionen", "Formulare, Popups und andere Plugin-Funktionen werden durch Shopify-Funktionen oder Apps ersetzt. Vor dem Aufbau erstellen wir eine Liste"),
   ("WordPress behalten", "Ist Ihr Blog groß, kann er auf einer Subdomain bei WordPress bleiben, während der Shop umzieht. Das wägen wir gegen den SEO-Effekt ab")],
  [("/beitragstitel/", "/blogs/news/beitragstitel"), ("/category/kategoriename/", "/blogs/news/tagged/kategoriename"), ("/ueber-uns/", "/pages/ueber-uns"), ("/shop/", "/collections/all")],
  ("Ist Shopify ein guter Ort für eine inhaltsstarke WordPress-Seite?", "Der Shopify-Blog bewältigt regelmäßige Artikel gut, ist aber schlanker als WordPress. Ist Inhalt Ihr Hauptprodukt, empfehlen wir womöglich, den Blog bei WordPress zu lassen und nur den Shop umzuziehen.")),
_mig("webflow", "Webflow",
  "Inhaber wechseln meist von Webflow, wenn E-Commerce zum Hauptgeschäft wird und sie eine Shop-Plattform rund um Produkte, Checkout, Lagerbestand und Apps wollen, bei starkem Markendesign.",
  [("Das Design wird neu aufgebaut", "Webflow-Layouts und Interaktionen lassen sich nicht nach Shopify exportieren. Wir bauen den Look in einem Shopify-Theme nach und behalten, was zählt: Marke, Abstände und wichtige Seitenlayouts"),
   ("CMS-Inhalte", "Webflow-CMS-Sammlungen lassen sich als CSV exportieren. Produkte werden zu Shopify-Produkten, Blog-Einträge zum Shopify-Blog"),
   ("Marketingseiten", "Sie können die ganze Website zu Shopify verlegen oder eine Webflow-Marketingseite unter eigener Adresse behalten. Wir helfen bei der Entscheidung, je nachdem, wie oft Sie sie bearbeiten"),
   ("Animationen", "Eigene Webflow-Animationen ziehen nicht um. Die nützlichen bauen wir mit Theme-Funktionen nach und halten die Seite schnell")],
  [("/product/produktname", "/products/produktname"), ("/category/kategoriename", "/collections/kategoriename"), ("/blog/beitragstitel", "/blogs/news/beitragstitel"), ("/about", "/pages/about")],
  ("Kann ich meine Webflow-Marketingseite behalten und nur den Shop umziehen?", "Ja. Viele Marken lassen die Marketingseite, wo sie ist, und ziehen nur den Shop um. Wir richten die Domain so ein, dass Käufer ohne Verwirrung zwischen beiden wechseln.")),
_mig("prestashop", "PrestaShop",
  "Inhaber wechseln meist von PrestaShop, um Modulkonflikte, Versions-Upgrades und Hosting-Pflege zu vermeiden, und um einen Shop zu bekommen, der im Alltag einfacher zu betreiben ist.",
  [("Kombinationen werden zu Varianten", "PrestaShop-Kombinationen werden zu Shopify-Varianten. Da Shopify bis zu drei Optionen pro Produkt erlaubt, strukturieren wir Produkte mit mehr Optionen um"),
   ("Module werden zu Apps", "Jedes Modul wird aufgelistet und durch eine Shopify-Funktion oder App ersetzt oder entfernt, wenn es nicht mehr gebraucht wird"),
   ("Sprachen und Shops", "Mehrsprachige und Multi-Shop-Setups werden mit Shopify Markets und Übersetzungen neu aufgebaut, mit einem klaren Plan je Sprache"),
   ("Produktmerkmale", "Produktmerkmale und Filter werden zu Tags, Metafeldern oder Kollektionsfiltern, je nachdem, wie Käufer tatsächlich suchen")],
  [("/12-produktname.html", "/products/produktname"), ("/5-kategoriename", "/collections/kategoriename"), ("/content/3-seitenname", "/pages/seitenname"), ("/blog/beitragstitel", "/blogs/news/beitragstitel")],
  ("PrestaShop nutzt Zahlen in den URLs. Lassen sich diese weiterleiten?", "Ja. Wir erstellen eine Weiterleitungsliste, die jede alte nummerierte Adresse der neuen Shopify-Adresse zuordnet, und laden sie in Shopify, damit alte Links und Suchergebnisse weiter funktionieren.")),
_mig("shopware", "Shopware",
  "Inhaber wechseln meist von Shopware, um die Kosten für individuelle Entwicklung und Wartung zu senken und ihren Shop auf einer gehosteten Plattform zu betreiben, die das eigene Team verwalten kann.",
  [("Shopping Experiences", "Mit Shopping Experiences gebaute Shopware-Layouts werden als Shopify-Theme-Abschnitte neu aufgebaut. Wir behalten die Struktur, die funktioniert, und vereinfachen den Rest"),
   ("Eigenschaften und Varianten", "Eigenschaften, Optionen und Cross-Selling-Daten werden Shopify-Varianten, Tags, Metafeldern und Setups für verwandte Produkte zugeordnet"),
   ("Sprachen und Rechtstexte", "Shops, die im deutschsprachigen Raum verkaufen, brauchen geprüfte Rechtstexte, Preisanzeige und Spracheinrichtung. Das gehen wir vor dem Livegang mit Ihnen durch"),
   ("Shopware-Versionen", "Shopware 5 und Shopware 6 exportieren Daten unterschiedlich. Wir prüfen zuerst Ihre Version und planen den Import danach")],
  [("/kategoriename/produktname", "/products/produktname"), ("/kategoriename/", "/collections/kategoriename"), ("/blog/beitragstitel", "/blogs/news/beitragstitel"), ("/seitenname", "/pages/seitenname")],
  ("Shopware-URLs hängen von Einstellungen ab. Wie gehen Sie damit um?", "Wir crawlen Ihren Live-Shop, um die echte Liste der Adressen zu erhalten, statt auf Standardwerte zu raten, und bauen die Weiterleitungsliste aus diesem Crawl.")),
_mig("opencart", "OpenCart",
  "Inhaber wechseln meist von OpenCart, wenn Erweiterungen, Hosting und Upgrades mehr Zeit kosten als das Verkaufen, oder wenn das Theme nicht mehr zur Marke passt.",
  [("Erweiterungen werden zu Apps", "Jede OpenCart-Erweiterung wird aufgelistet und durch eine Shopify-Funktion oder App ersetzt oder entfernt"),
   ("Alte URL-Formate", "Viele OpenCart-Shops nutzen Adressen wie index.php?route=product/product&amp;product_id=12. Diese werden in der Weiterleitungsliste neuen Shopify-Adressen zugeordnet"),
   ("Produktoptionen", "OpenCart-Optionen werden zu Shopify-Varianten, mit einem Plan für Produkte mit mehr als drei Optionen"),
   ("Theme", "OpenCart-Themes ziehen nicht um. Das Design wird auf einem Shopify-Theme neu aufgebaut")],
  [("/index.php?route=product/product&amp;product_id=12", "/products/produktname"), ("/index.php?route=product/category&amp;path=20", "/collections/kategoriename"), ("/produktname (wenn SEO-URLs aktiv sind)", "/products/produktname"), ("/index.php?route=information/information&amp;information_id=4", "/pages/seitenname")],
  ("Mein OpenCart-Shop hat keine sauberen URLs. Ist eine Weiterleitung trotzdem möglich?", "Ja. Das Weiterleitungs-Werkzeug von Shopify arbeitet mit vollständigen alten Adressen einschließlich des Teils hinter dem Fragezeichen, und wir ordnen die wichtigen durch einen Crawl Ihres Shops zu.")),
_mig("bigcommerce", "BigCommerce",
  "Inhaber wechseln meist von BigCommerce, wenn sie ein größeres App-Angebot, einfachere Bearbeitung im Alltag oder engere Anbindung an Vertriebskanäle wie TikTok Shop und Google wollen.",
  [("Produkte und Optionen", "BigCommerce-Produkte lassen sich als CSV exportieren. Optionen und Modifikatoren werden auf Shopify-Varianten umgestellt, mit einem Plan für Produkte mit mehr als drei Optionen"),
   ("Kurze URLs", "BigCommerce-Produktadressen liegen oft direkt unter der Domain. Shopify setzt /products/ davor, daher ist eine vollständige Weiterleitungsliste nötig"),
   ("Kunden und Bestellungen", "Kunden und frühere Bestellungen lassen sich als Datensätze importieren. Passwörter lassen sich nicht übertragen"),
   ("Apps und Kanäle", "Wir listen Ihre BigCommerce-Apps und -Kanäle auf und richten vor dem Livegang die Shopify-Entsprechungen ein")],
  [("/produktname/", "/products/produktname"), ("/kategoriename/", "/collections/kategoriename"), ("/blog/beitragstitel/", "/blogs/news/beitragstitel"), ("/seitenname/", "/pages/seitenname")],
  ("Kann ich von BigCommerce umziehen, ohne den Shop offline zu nehmen?", "Ja. Der neue Shop wird aufgebaut und getestet, während der alte weiter verkauft. Nur der letzte Domain-Wechsel braucht ein kurzes, geplantes Zeitfenster.")),
_mig("square", "Square",
  "Inhaber wechseln meist von Square Online, wenn sie mehr Gestaltungsspielraum, stärkere Marketing- und SEO-Werkzeuge und einen Online-Shop wollen, der über ein einfaches Setup hinaus wachsen kann.",
  [("Square-Artikelbibliothek", "Ihre Produkte liegen im Square-Katalog, der auch den Verkauf vor Ort antreiben kann. Wir entscheiden mit Ihnen, ob Square für Zahlungen vor Ort bleibt oder Shopify beides übernimmt"),
   ("Zahlungen", "Online-Zahlungen ändern sich mit dem Umzug. Wir richten die in Ihrem Land verfügbaren Zahlungsarten ein und testen den Checkout vor dem Livegang"),
   ("Katalog-Export", "Artikel werden aus Square als Tabelle exportiert, bereinigt und mit Bildern und Optionen in Shopify importiert"),
   ("Design", "Square-Online-Seiten werden auf einem Shopify-Theme neu aufgebaut, da sich das Design nicht exportieren lässt")],
  [("/product/produktname/ID", "/products/produktname"), ("/shop/kategoriename/ID", "/collections/kategoriename"), ("/about", "/pages/about"), ("/s/order", "Shopify-Warenkorb und -Checkout (keine Weiterleitung nötig)")],
  ("Kann ich Square in meinem Ladengeschäft weiter nutzen?", "Oft ja, aber es hängt von Ihrem Setup ab. Wir prüfen, ob Sie Square für den Verkauf vor Ort behalten oder zu Shopify POS wechseln, und planen den Bestandsabgleich danach.")),
]

def _mig_special(page, move_html=None, addr=None, process=None, cannot=None, faqs=None):
    secs = list(page["sections"])
    if move_html: secs[1] = (secs[1][0], move_html)
    if addr: secs[3] = (secs[3][0] if addr[0] is None else addr[0], addr[1])
    if process: secs[4] = (secs[4][0], process)
    if cannot: secs[6] = (secs[6][0], cannot)
    page["sections"] = secs
    if faqs: page["faqs"] = faqs
    return page

_ebay = _mig("ebay", "eBay",
  "Verkäufer wechseln meist von eBay zu Shopify, wenn sie einen eigenen Shop wollen: eigene Marke und eigene Kundenbeziehungen, eigene Preise und Richtlinien, und keine Marktplatzgebühren oder Regeln, die das Aussehen des Shops bestimmen.",
  [("Angebote aus einem Bericht", "eBay lässt Verkäufer ihre Angebote im Seller Hub als Tabelle herunterladen. Wir bereinigen Titel, schreiben Beschreibungen neu, ordnen Variationen den Shopify-Varianten zu und laden Bilder in der von Shopify benötigten Qualität neu hoch"),
   ("Käufer bleiben bei eBay", "eBay gibt die Kontaktdaten Ihrer Käufer nicht für Marketing heraus, ein Shopify-Shop startet daher mit einer leeren Kundenliste. Wir richten E-Mail- und Pop-up-Erfassung ein, damit Sie vom ersten Tag an Ihre eigene Liste aufbauen"),
   ("Bewertungen ziehen nicht um", "Ihre eBay-Bewertungen und Ihr Bewertungsprofil bleiben bei eBay. Der neue Shop beginnt von vorn, deshalb planen wir, wie Sie Bewertungen Ihrer ersten Shopify-Kunden sammeln"),
   ("Auf beiden verkaufen", "Viele Verkäufer lassen eBay offen, während der neue Shop wächst. Wir können einen Marktplatz-Konnektor einrichten, damit der Bestand in beiden Kanälen abgeglichen bleibt, oder vollständig umziehen. Das klären wir vor dem Aufbau mit Ihnen"),
   ("eBay-Regeln zu Links", "eBay beschränkt, Käufer in Angeboten und Nachrichten von eBay wegzulenken. Wir planen, wie Sie den neuen Shop bewerben, etwa mit Beilagen im Paket, E-Mail und Social Media, damit Sie die Regeln von eBay einhalten")],
  [("ebay.de/itm/ARTIKELNUMMER", "Bleibt bei eBay. Eine Weiterleitung ist nicht möglich, weil die Adresse eBay gehört"), ("Adresse Ihres eBay-Shops", "Bleibt bei eBay. Lenken Sie neuen Traffic stattdessen auf Ihre eigene Domain"), ("Ihre eigene Domain (falls vorhanden)", "Wird mit Shopify verbunden, es gibt also nichts Altes weiterzuleiten"), ("Produkttitel und Beschreibungen", "Auf Shopify neu geschrieben, damit die neuen Seiten bei Google gefunden werden")],
  ("Kann ich weiter auf eBay verkaufen, während ich einen Shopify-Shop eröffne?", "Oft ja. Es hängt von den eBay-Regeln für Ihr Konto und Ihre Kategorie ab. Wir prüfen Ihr Setup mit Ihnen und verbinden dann beide, damit der Bestand abgeglichen bleibt, oder planen einen vollständigen Umzug."))
_ebay = _mig_special(_ebay,
  move_html="<ul><li>Produktangebote, Variationen, Bilder und Preise</li><li>Kollektionen, die aus Ihren eBay-Kategorien entstehen</li><li>Eine frische Kundenlisten-Einrichtung (eBay teilt keine Kontaktdaten der Käufer)</li><li>Richtlinien, Versand und Rückgabe in Shopify eingerichtet</li><li>Produkttitel und Beschreibungen, für die Google-Suche neu geschrieben</li><li>Shop-Seiten wie Über uns, Kontakt und Richtlinien</li></ul>",
  addr=(None, "<p>Ihre eBay-Angebote liegen bei eBay und lassen sich deshalb nicht zu Shopify weiterleiten. Wir können dafür sorgen, dass der neue Shop eigenständig gefunden wird: klare Produkttitel, Beschreibungen und Seitentitel, eine an Google gesendete Sitemap und Ihre Markenseiten von Anfang an.</p>"
        '<table class="stack"><thead><tr><th>eBay-Adresse (typisch)</th><th>Neue Shopify-Adresse</th></tr></thead><tbody>'
        "<tr><td>ebay.de/itm/ARTIKELNUMMER</td><td>Bleibt bei eBay. Eine Weiterleitung ist nicht möglich, weil die Adresse eBay gehört</td></tr>"
        "<tr><td>Adresse Ihres eBay-Shops</td><td>Bleibt bei eBay. Lenken Sie neuen Traffic stattdessen auf Ihre eigene Domain</td></tr>"
        "<tr><td>Ihre eigene Domain (falls vorhanden)</td><td>Wird mit Shopify verbunden, es gibt also nichts Altes weiterzuleiten</td></tr>"
        "<tr><td>Produkttitel und Beschreibungen</td><td>Auf Shopify neu geschrieben, damit die neuen Seiten bei Google gefunden werden</td></tr></tbody></table>"
        "<p>Ein neuer Shop hat keine Suchhistorie, der Traffic wächst deshalb mit der Zeit. Wir versprechen kein Ranking und keinen Umsatz.</p>"),
  process="<ol><li><strong>Audit.</strong> Wir prüfen Ihre Angebote, Kategorien, Preise und was bei eBay tatsächlich Umsatz bringt.</li><li><strong>Plan und Angebot.</strong> Sie erhalten ein schriftliches Festpreis-Angebot: was umzieht, was neu geschrieben wird und was bei eBay bleibt.</li><li><strong>Aufbau auf Shopify.</strong> Theme, Produkte, Kollektionen, Seiten, Zahlung, Versand und Richtlinien, auf Smartphones geprüft.</li><li><strong>Angebote übertragen.</strong> Der eBay-Bericht wird bereinigt und in Etappen importiert, nach jeder Etappe prüfen wir Mengen und Stichproben.</li><li><strong>Auffindbarkeit.</strong> Titel und Beschreibungen für die Suche, Sitemap für Google, Erfassung von E-Mail-Adressen.</li><li><strong>Test und Livegang.</strong> Checkout, E-Mails, Tracking und Geschwindigkeit werden getestet, dann geht der Shop online.</li><li><strong>Nach dem Livegang.</strong> Wir beobachten Fehler und Suchdaten in den ersten Wochen und beheben, was auftaucht.</li></ol>",
  cannot="<ul><li>eBay-Bewertungen und Kontaktdaten von Käufern lassen sich nicht übertragen.</li><li>eBay-Angebotsadressen lassen sich nicht zu Ihrem neuen Shop weiterleiten.</li><li>Niemand kann Rankings oder Umsatz nach einem Umzug garantieren.</li></ul><p>Mehr zum Ablauf finden Sie auf der Seite <a href=\"{p}de/shopify-migration/\">Shopify Migration</a>.</p>",
  faqs=[
    ("Wie lange dauert der Umzug von eBay zu Shopify?", "Das hängt von der Zahl der Angebote, vom Umfang des Design-Aufbaus und von Ihren Apps ab. Den Zeitplan bestätigen wir in Ihrem schriftlichen Angebot, nachdem wir Ihre Angebote geprüft haben."),
    ("Kann ich meine eBay-Bewertungen mitnehmen?", "Nein. Bewertungen und Ihr Bewertungsprofil bleiben bei eBay. Der neue Shop beginnt von vorn, wir planen mit Ihnen, wie Sie Bewertungen Ihrer ersten Shopify-Kunden sammeln."),
    ("Bekomme ich die Kontaktdaten meiner eBay-Käufer?", "Nein. eBay gibt sie nicht für Marketing heraus. Wir richten E-Mail- und Pop-up-Erfassung ein, damit Sie ab dem ersten Tag Ihre eigene Kundenliste aufbauen."),
    ("Kann ich weiter auf eBay verkaufen, während ich einen Shopify-Shop eröffne?", "Oft ja. Es hängt von den eBay-Regeln für Ihr Konto und Ihre Kategorie ab. Wir prüfen Ihr Setup mit Ihnen und verbinden dann beide, damit der Bestand abgeglichen bleibt, oder planen einen vollständigen Umzug."),
    ("Was kostet das?", "Sie erhalten nach der Prüfung Ihrer Angebote ein Festpreis-Angebot. Der Preis hängt von Katalog, Design-Arbeit, Sprachen und Apps ab. Wie Angebote funktionieren, steht auf der Preisseite."),
  ])
_s2s = _mig("shopify", "Shopify",
  "Inhaber wechseln aus mehreren Gründen von einem Shopify-Shop zu einem anderen: eine neue Marke oder Firma, die Zusammenlegung zweier Shops, ein anderer Markt oder eine andere Währungs-Einrichtung, das Upgrade auf Shopify Plus oder die Übernahme eines Shops von einer anderen Agentur.",
  [("Produkte und Kollektionen", "Produkte, Varianten, Bilder, Kollektionen und Metafelder werden exportiert und mit unveränderten Handles importiert, damit die Produktadressen identisch bleiben"),
   ("Theme und Einstellungen", "Das Theme und seine Einstellungen werden kopiert. Apps werden neu installiert und eingerichtet, denn App-Daten wandern nicht von allein zwischen Shops"),
   ("Kunden und Bestellungen", "Kunden und frühere Bestellungen lassen sich als Datensätze importieren. Passwörter lassen sich nicht übertragen, Kunden vergeben ein neues"),
   ("Geschenkgutscheine, Abonnements und Bewertungen", "Guthaben von Geschenkgutscheinen, aktive Abonnements und Bewertungen brauchen jeweils einen eigenen Plan, deshalb klären wir sie vor dem Angebot")],
  [("/products/produktname", "/products/produktname (gleiche Adresse, wenn der Handle bleibt)"), ("/collections/kollektionsname", "/collections/kollektionsname"), ("/blogs/news/beitragstitel", "/blogs/news/beitragstitel"), ("altershop.de (Domain)", "neushop.de (301 auf Domain-Ebene oder Domain umziehen)")],
  ("Kann ich meine Domain von einem Shopify-Shop zu einem anderen umziehen?", "Ja. Eine Domain lässt sich zwischen Shopify-Shops verschieben. Wir planen den Zeitpunkt so, dass Checkout, Zahlungen und Tracking im neuen Shop vorher getestet sind."))
_s2s = _mig_special(_s2s,
  cannot="<ul><li>Kundenpasswörter lassen sich nicht übertragen. Kunden vergeben nach dem Livegang ein neues Passwort.</li><li>App-Daten und App-Einstellungen wandern nicht von allein, Apps werden im neuen Shop neu eingerichtet.</li><li>Niemand kann Rankings oder Umsatz nach einem Umzug garantieren.</li></ul><p>Mehr zum Ablauf finden Sie auf der Seite <a href=\"{p}de/shopify-migration/\">Shopify Migration</a>.</p>")
DE_PAGES += [_ebay, _s2s]

# ---------- German niche service pages ----------
def _stores_de(items):
    li = "".join('<li><a href=\"%s\" target=\"_blank\" rel=\"noopener noreferrer\"><strong>%s</strong></a> (%s)</li>' % (u, n, d) for n, u, d in items)
    return '<p>Shops aus unserem Portfolio in diesem Bereich (öffnen Sie einen, um die Live-Seite zu sehen):</p><ul>%s</ul><p>Mehr dazu auf der <a href=\"{p}de/projekte/\">Projektseite</a>.</p>' % li

_PRICE_DE = ("Preise", "<p>Die Store-Launch-Pakete sind einmalige Projekte: Starter ab 500 US-Dollar, Growth ab 1.500 US-Dollar und Premium ab 5.000 US-Dollar. Growth-Marketing-Pläne (Werbung, Conversion-Optimierung und laufende Optimierung) beginnen bei 2.000 US-Dollar pro Monat, das Werbebudget zahlen Sie direkt an Meta, Google und TikTok. Nachdem Sie uns Ihren Shop-Link und Ihre Ziele geschickt haben, erhalten Sie ein Festpreis-Angebot. Alle Details stehen auf der <a href=\"{p}de/preise/\">Preisseite</a>.</p>")

def _niche(slug, nav, title, h1, desc, lead, sections, faqs):
    return {"slug": slug, "en_twin": "services/%s/" % slug_en[slug], "nav": nav, "title": title, "stitle": title + " | Moses Mastery",
            "h1": h1, "desc": desc, "lead": lead, "sections": sections, "faqs": faqs, "related": []}

slug_en = {
 "shopify-designer-fuer-bekleidungsmarken": "shopify-designer-for-apparel-brands",
 "shopify-designer-fuer-schmuckshops": "shopify-designer-for-jewelry-stores",
 "shopify-experte-fuer-wellness-und-hautpflege": "shopify-expert-for-wellness-and-skincare-brands",
 "shopify-experte-fuer-food-und-tiermarken": "shopify-expert-for-food-and-pet-brands",
 "shopify-experte-fuer-print-on-demand": "shopify-expert-for-print-on-demand-brands",
 "shopify-experte-beauftragen": "hire-a-shopify-expert",
}

DE_PAGES += [
_niche("shopify-designer-fuer-bekleidungsmarken", "Mode &amp; Streetwear",
 "Shopify Designer für Bekleidungs- und Streetwear-Marken",
 "Shopify Designer für Bekleidungs- und Streetwear-Marken",
 "Shopify Shop-Design, Conversion-Optimierung und Meta-Werbung für Bekleidungs-, Streetwear- und Modemarken. Echte Mode-Shops ansehen und ein Festpreis-Angebot erhalten.",
 "Modekäufer kaufen mit den Augen und springen wegen Zweifeln an Passform, Versand und Rückgabe ab. Wir gestalten und optimieren Shopify-Modeshops so, dass diese Zweifel beantwortet sind, bevor der Käufer fragen muss.",
 [("Was Modeshops brauchen", "<ul><li><strong>Schnelle, visuelle Kollektionsseiten</strong> mit Filtern nach Größe, Farbe und Preis, die auf dem Smartphone gut funktionieren.</li><li><strong>Produktseiten, die Passformfragen beantworten:</strong> Größentabellen, Maße des Models, Stoffdetails und klare Fotos jeder Farbe.</li><li><strong>Varianten und Bestand,</strong> die Käufer nicht frustrieren: ausverkaufte Größen, Benachrichtigung bei Wiederverfügbarkeit und Drops oder Vorbestellungen.</li><li><strong>Klare Versand- und Rückgabeinfos</strong> auf der Produktseite und im Warenkorb, denn Retouren sind die größte Sorge im Online-Modehandel.</li><li><strong>Merchandising und Bundles</strong> wie Outfits, Kollektionen und Sets, die den durchschnittlichen Bestellwert erhöhen.</li></ul>"),
  ("So helfen wir", "<p>Bei neuen Shops übernehmen wir Design und Aufbau. Bei Shops, die schon verkaufen, prüfen wir Produktseite, Warenkorb und Checkout, beheben, was Umsatz kostet, und unterstützen dann das Wachstum mit <a href=\"{p}de/meta-google-werbung-shopify/\">Meta-, Google- und TikTok-Werbung</a> und <a href=\"{p}de/shopify-seo-agentur/\">Shopify SEO</a>. Wenn Sie zwischen Neubau und Korrekturen schwanken, lesen Sie <a href=\"{p}de/blog/shopify-redesign-oder-optimierung/\">Redesign oder Optimierung</a>. Drucken Sie auf Bestellung oder verkaufen Sie eigene Designs, sehen Sie sich unsere Seite für <a href=\"{p}de/shopify-experte-fuer-print-on-demand/\">Print-on-Demand- und Made-to-Order-Marken</a> an.</p>"),
  ("Modeshops in unserem Portfolio", _stores_de([("D42 Multiverse", "https://d42multiverse-shop.com/", "Streetwear"), ("WEARELUXE", "https://weareluxe.shop/", "Unisex-Mode"), ("Aerosoul", "https://aerosoul.co.uk/", "Mode"), ("Incarnie", "https://incarnie.com/", "Mode")])),
  _PRICE_DE],
 [("Können Sie einen Shopify-Shop für eine Modemarke gestalten?", "Ja. Wir gestalten und bauen Shopify-Shops für Bekleidungs- und Streetwear-Marken, einschließlich Kollektionsseiten, Größentabellen, Varianten und Rückgabeinformationen."),
  ("Wie senken Sie Retouren und Größenfragen?", "Indem wir Passformangaben dort platzieren, wo Käufer sie brauchen: Größentabellen, Maße des Models, Stoffdetails und klare Fotos auf jeder Produktseite."),
  ("Schalten Sie auch Werbung für Modemarken?", "Ja. Wir richten Meta-, Google- und TikTok-Kampagnen mit Tracking, kreativer Beratung und Retargeting ein. Das Werbebudget zahlen Sie direkt an die Plattformen."),
  ("Was kostet das?", "Die Store-Launch-Pakete beginnen bei 500 US-Dollar. Laufende Wachstumspläne beginnen bei 2.000 US-Dollar pro Monat. Nachdem Sie uns Ihren Shop-Link und Ihre Ziele geschickt haben, erhalten Sie ein Festpreis-Angebot.")]),
_niche("shopify-designer-fuer-schmuckshops", "Schmuckshops",
 "Shopify Designer für Schmuckshops",
 "Shopify Designer für Schmuckshops",
 "Shopify Shop-Design, Conversion-Optimierung und Werbung für Schmuckmarken. Vertrauen aufbauen, jedes Detail zeigen und den Bestellwert steigern. Echte Schmuckshops ansehen.",
 "Schmuck ist ein Vertrauenskauf. Käufer müssen das Detail sehen, an die Qualität glauben und sich beim Bezahlen sicher fühlen. Wir gestalten Shopify-Schmuckshops, die genau das leisten.",
 [("Was Schmuckshops brauchen", "<ul><li><strong>Produktseiten mit Fokus aufs Detail:</strong> Nahaufnahmen, Fotos am Model, Angaben zu Größe und Material.</li><li><strong>Vertrauenssignale:</strong> Bewertungen, Zertifikate, Garantie, sicherer Checkout und klare Rückgabebedingungen in der Nähe des Kaufbuttons.</li><li><strong>Höherer Bestellwert:</strong> Sets, Paare, Geschenkoptionen, Gravur- oder Größen-Extras und Vorschläge „Komplettieren Sie den Look“.</li><li><strong>Geschenkablauf:</strong> Geschenkverpackung, Grußnachricht und Liefertermine, denn viele Käufe sind Geschenke.</li><li><strong>Geschwindigkeit trotz schwerer Bilder:</strong> scharfe Fotos, die mobil trotzdem schnell laden.</li></ul>"),
  ("So helfen wir", "<p>Wir bauen den Shop neu auf oder um und verbessern dann die Conversion mit einem <a href=\"{p}de/shopify-conversion-optimierung/\">CRO-Audit</a> Seite für Seite. Käufer holen wir über <a href=\"{p}de/meta-google-werbung-shopify/\">Meta-, Google- und TikTok-Werbung</a> und <a href=\"{p}de/shopify-seo-agentur/\">Shopify SEO</a>, einschließlich <a href=\"{p}de/google-merchant-center-hilfe/\">Google Merchant Center</a>, damit Ihre Produkte in den Shopping-Ergebnissen erscheinen können.</p>"),
  ("Schmuckshops in unserem Portfolio", _stores_de([("Rosie Ray", "https://rosieray.com/", "Schmuck"), ("Si'bella Atelier", "https://sibellaatelier.com/", "Schmuck"), ("Diamond Land", "https://diamond-land.be/", "Diamanten und Schmuck"), ("LushStonez", "https://www.lushstonez.com/", "Edelsteinschmuck")])),
  _PRICE_DE],
 [("Gestalten Sie Shopify-Shops für Schmuckmarken?", "Ja. Wir gestalten und bauen Shopify-Schmuckshops mit detailreichen Produktseiten, Vertrauenssignalen und Geschenkoptionen."),
  ("Wie bauen Sie Vertrauen für eine neue Schmuckmarke auf?", "Mit Bewertungen, klaren Angaben zu Material und Zertifikaten, sichtbaren Rückgabe- und Garantiebedingungen, sicherem Checkout und durchgehend hochwertiger Fotografie."),
  ("Können Sie Schmuckshops helfen, bei Google Shopping zu erscheinen?", "Ja. Die Einrichtung des Google Merchant Centers gehört zu unserer Arbeit an Shopify SEO und Google-Werbung."),
  ("Was kostet das?", "Die Store-Launch-Pakete beginnen bei 500 US-Dollar, die Wachstumspläne bei 2.000 US-Dollar pro Monat. Nach der Prüfung Ihres Shops erhalten Sie ein Festpreis-Angebot.")]),
_niche("shopify-experte-fuer-wellness-und-hautpflege", "Wellness &amp; Hautpflege",
 "Shopify Experte für Wellness- und Hautpflege-Marken",
 "Shopify Experte für Wellness-, Nahrungsergänzungs- und Hautpflege-Marken",
 "Shopify Shop-Design, Abos, Conversion-Optimierung und Werbung für Wellness-, Nahrungsergänzungs- und Hautpflege-Marken. Echte Shops ansehen und ein Festpreis-Angebot erhalten.",
 "Käufer von Wellness- und Hautpflegeprodukten wollen Belege, klare Inhaltsstoffe und einen Grund, wiederzukommen. Wir bauen Shopify-Shops, die das Produkt einfach erklären und aus Erstbestellungen Stammkunden machen.",
 [("Was Wellness- und Hautpflege-Shops brauchen", "<ul><li><strong>Klare Produktaufklärung:</strong> Inhaltsstoffe, Anwendung, für wen das Produkt gedacht ist und was Käufer erwarten können, in einfacher Sprache.</li><li><strong>Social Proof:</strong> Bewertungen, Vorher-nachher-Fotos, wo Sie sie verwenden dürfen, und Angaben von Experten oder Laboren.</li><li><strong>Abos und Nachfüllungen:</strong> Abonnieren und sparen, damit Wiederholungskäufe ohne zusätzliche Werbung passieren.</li><li><strong>Bundles und Routinen,</strong> die den durchschnittlichen Bestellwert erhöhen, etwa Starter-Sets und komplette Anwendungen.</li><li><strong>Zulässige Aussagen:</strong> Werbeplattformen und Behörden sind bei Gesundheitsversprechen streng, Texte und Werbemittel brauchen daher Sorgfalt. Prüfen Sie die Regeln, die für Sie gelten.</li></ul>"),
  ("So helfen wir", "<p>Wir gestalten den Shop, richten die Grundlagen der Kundenbindung ein und schalten <a href=\"{p}de/meta-google-werbung-shopify/\">Meta-, Google- und TikTok-Werbung</a>, wobei das Tracking zuerst steht. Ein <a href=\"{p}de/shopify-conversion-optimierung/\">CRO-Audit</a> zeigt, wo Käufer zwischen Produktseite und Checkout abspringen.</p>"),
  ("Shops in unserem Portfolio", _stores_de([("Ritual", "https://ritual.com/", "Wellness und Nahrungsergänzung"), ("Levels", "https://www.levels.com/", "Gesundheit und Wellness"), ("NOTOX Skin Lab", "https://notoxskinlab.com/", "Hautpflege")])),
  _PRICE_DE],
 [("Arbeiten Sie mit Marken für Nahrungsergänzung und Hautpflege?", "Ja. Wir gestalten, optimieren und vermarkten Shopify-Shops für Wellness-, Nahrungsergänzungs- und Hautpflege-Marken."),
  ("Können Sie Abos in Shopify einrichten?", "Ja. Abonnieren-und-sparen- und Nachfüll-Abläufe lassen sich mit Shopify-Abo-Apps einrichten, und wir gestalten die Produktseite darauf aus."),
  ("Können Sie Verkaufsergebnisse versprechen?", "Nein. Die Ergebnisse hängen von Produkt, Angebot, Budget und Wettbewerb ab. Wir richten klares Tracking ein und berichten echte Zahlen."),
  ("Was kostet das?", "Die Store-Launch-Pakete beginnen bei 500 US-Dollar, die Wachstumspläne bei 2.000 US-Dollar pro Monat, abgestimmt auf Ihren Shop und Ihre Ziele.")]),
_niche("shopify-experte-fuer-food-und-tiermarken", "Food, Getränke &amp; Tierbedarf",
 "Shopify Experte für Food-, Getränke- und Tierbedarf-Marken",
 "Shopify Experte für Food-, Getränke- und Tierbedarf-Marken",
 "Shopify Shop-Design, Abos, Conversion-Optimierung und Werbung für Food-, Getränke- und Tierbedarf-Marken. Echte Shops ansehen und ein Festpreis-Angebot erhalten.",
 "Lebensmittel, Getränke und Tierprodukte leben von Wiederholungsbestellungen, sorgfältigem Versand und Vertrauen. Wir bauen Shopify-Shops, in denen das Nachbestellen leicht ist und sich der erste Kauf sicher anfühlt.",
 [("Was Food-, Getränke- und Tierbedarf-Shops brauchen", "<ul><li><strong>Ablauf für Wiederholungsbestellungen:</strong> Abos, Nachbestell-Buttons und Bundles für Produkte, die Käufern ausgehen.</li><li><strong>Klare Versandregeln:</strong> Liefergebiete, Termine, Verpackung und Bestellschlusszeiten, besonders bei frischen oder verderblichen Waren.</li><li><strong>Appetitliche, ehrliche Produktseiten:</strong> Zutaten, Allergene, Größen sowie Hinweise zu Portion oder Fütterung.</li><li><strong>Geschenk- und Bundle-Optionen,</strong> die den Bestellwert rund um Feiertage und Jahreszeiten steigern.</li><li><strong>Lokaler und regionaler Suchbezug:</strong> Kollektionsseiten und SEO für die Orte, in die Sie liefern.</li></ul>"),
  ("So helfen wir", "<p>Wir gestalten und bauen den Shop, verbessern Produktseite und Checkout und holen Kunden mit <a href=\"{p}de/meta-google-werbung-shopify/\">Meta-, Google- und TikTok-Werbung</a> und <a href=\"{p}de/shopify-seo-agentur/\">Shopify SEO</a>.</p>"),
  ("Shops in unserem Portfolio", _stores_de([("Farmyard Fine Dining", "https://farmyardfinedining.com/", "Food und Getränke"), ("Mewyoo", "https://mewyoo.com/", "Tierbedarf")])),
  _PRICE_DE],
 [("Arbeiten Sie mit Food- und Tierbedarf-Marken?", "Ja. Wir gestalten, optimieren und vermarkten Shopify-Shops für Food-, Getränke- und Tierbedarf-Marken."),
  ("Können Sie Abos für Wiederholungsbestellungen einrichten?", "Ja. Abo- und Nachbestell-Abläufe lassen sich mit Shopify-Apps ergänzen, und die Produktseiten werden darauf ausgelegt."),
  ("Können Sie bei Versandinformationen für verderbliche Produkte helfen?", "Ja. Wir machen Liefergebiete, Termine und Regeln auf Produktseiten, im Warenkorb und im Checkout klar. Was möglich ist, entscheiden Ihr Versanddienstleister und die geltenden Vorschriften."),
  ("Was kostet das?", "Die Store-Launch-Pakete beginnen bei 500 US-Dollar, die Wachstumspläne bei 2.000 US-Dollar pro Monat, nach der Prüfung Ihres Shops angeboten.")]),
_niche("shopify-experte-fuer-print-on-demand", "Print-on-Demand &amp; Made-to-Order",
 "Shopify Experte für Print-on-Demand- und Made-to-Order-Marken",
 "Shopify Experte für Print-on-Demand- und Made-to-Order-Marken",
 "Shopify Shop-Design und Einrichtung für Print-on-Demand-, DTG- und Made-to-Order-Bekleidungsmarken: Lieferzeit-Hinweise, Größen- und Farbvarianten, individuelle Designwünsche und eine klare Rückgaberegel.",
 "Ein Made-to-Order-Shop funktioniert anders als ein normaler Shop: Gedruckt wird erst, wenn die Bestellung eingeht. Wir richten Shopify-Shops so ein, dass Käufer das klar verstehen. So gibt es weniger Überraschungen, weniger Streitfälle und eine einfachere tägliche Druckliste.",
 [("Was Made-to-Order-Marken brauchen", "<ul><li><strong>Klare Lieferzeiten.</strong> Ein sichtbarer Hinweis „Auf Bestellung gefertigt, Versand in X Tagen“ auf Produktseiten, im Warenkorb, im Checkout und in Ihrer Versandrichtlinie.</li><li><strong>Keine falschen Bestandsangaben.</strong> Produkteinstellungen, mit denen Sie weiterverkaufen können, ohne Shirts zu zählen, die Sie noch nicht gedruckt haben.</li><li><strong>Saubere Größen- und Farbvarianten</strong> mit Größentabelle, damit Käufer richtig wählen und die Retouren niedrig bleiben.</li><li><strong>Eine Rückgaberegel, die zu individuellen Artikeln passt,</strong> in einfachen Worten. Sie legen die Regeln fest, der Shop zeigt sie dort, wo Käufer suchen.</li><li><strong>Ein Bestellablauf für Ihre Druckliste,</strong> etwa mit Bestell-Tags und Filtern, damit Sie sehen, was heute gedruckt werden muss.</li><li><strong>Optionale Wünsche für eigene Designs.</strong> Eine einfache Seite, auf der Kunden Grafik und Angaben senden, Sie prüfen Druckqualität und Rechte, senden ein Angebot, und der Kunde zahlt über einen sicheren Link.</li></ul>"),
  ("So helfen wir", "<p>Bei neuen Marken gestalten und bauen wir den Shop rund um Ihre Produkte und Ihren Produktionsablauf. Bei Shops, die schon verkaufen, prüfen wir Produktseite, Warenkorb und Checkout und beheben, was Umsatz kostet. Wenn Sie nicht sicher sind, ob Neubau oder Verbesserung besser ist, lesen Sie <a href=\"{p}de/blog/shopify-redesign-oder-optimierung/\">Redesign oder Optimierung</a>, und für das Gefundenwerden bei Google <a href=\"{p}blog/shopify-seo-for-clothing-stores/\" hreflang=\"en\" lang=\"en\">Shopify SEO für Bekleidungsshops</a> (Englisch). Das größere Bild der Mode sehen Sie auf unserer Seite für <a href=\"{p}de/shopify-designer-fuer-bekleidungsmarken/\">Bekleidungs- und Streetwear-Marken</a>.</p>"),
  _PRICE_DE],
 [("Können Sie einen Shopify-Shop für Made-to-Order oder DTG-Druck einrichten?", "Ja. Wir richten den Shop so ein, dass Käufer Lieferzeiten klar sehen, Produkte nicht an Bestandszahlen gebunden sind und Ihre Bestellungen für die Produktion leicht zu ordnen sind."),
  ("Brauche ich eine Print-on-Demand-App, wenn ich unsere Shirts selbst drucke?", "Nicht unbedingt. Apps verbinden Sie mit externen Druckpartnern. Drucken Sie im eigenen Haus, brauchen Sie vor allem die richtigen Einstellungen für Produkte, Versand und Bestellungen, die wir einrichten."),
  ("Können Kunden eigene Designs anfragen?", "Ja. Der einfache Weg ist eine Anfrageseite, auf der Kunden Grafik und Angaben hochladen, Sie prüfen sie, senden ein Angebot, und der Kunde zahlt über einen sicheren Link. Eine Live-Designvorschau ist möglich, kostet aber mehr und braucht meist eine kostenpflichtige App."),
  ("Wie gehen Sie mit dem Urheberrecht an Kundendesigns um?", "Das Anfrageformular kann Kunden bestätigen lassen, dass sie die Rechte besitzen, und festhalten, dass Sie ein Design ablehnen dürfen. Lassen Sie den genauen Wortlaut für Ihr Unternehmen prüfen. Das ist keine Rechtsberatung."),
  ("Was kostet das?", "Die Store-Launch-Pakete beginnen bei 500 US-Dollar. Laufende Wachstumspläne beginnen bei 2.000 US-Dollar pro Monat. Nachdem Sie uns Ihren Shop-Link und Ihre Ziele geschickt haben, erhalten Sie ein Festpreis-Angebot.")]),
_niche("shopify-experte-beauftragen", "Shopify Experte beauftragen",
 "Shopify Experte beauftragen: Worauf Sie achten sollten und was es kostet",
 "Shopify Experte beauftragen für Design, SEO, Werbung und Conversion",
 "Sie möchten einen Shopify-Experten beauftragen? Was ein guter Experte leistet, was Sie vorher fragen sollten, Warnsignale, echte Paketpreise und wie Sie ein Festpreis-Angebot erhalten.",
 "Wir sind Moses Daniel, ein Shopify-Experte, der Online-Shops gestaltet, aufbaut und wachsen lässt. Diese Seite erklärt, was Sie erwarten können, was Sie jeden Experten vor der Beauftragung fragen sollten und wie wir arbeiten, damit Sie mit klaren Informationen entscheiden können.",
 [("Was macht ein Shopify-Experte eigentlich?", "<ul><li><strong>Shop-Design und Aufbau:</strong> neue Shops, Theme-Anpassung und Redesigns.</li><li><strong>Conversion-Optimierung:</strong> herausfinden, was Besucher vom Kauf abhält, und es beheben.</li><li><strong>Shopify SEO:</strong> dafür sorgen, dass die richtigen Käufer Ihre Produkte bei Google finden.</li><li><strong>Werbung:</strong> Meta-, Google- und TikTok-Kampagnen mit sauberem Tracking.</li><li><strong>Automatisierung und Einrichtung:</strong> Checkout, Versand, E-Mail-Abläufe und Apps, die Ihnen Zeit sparen.</li></ul><p>Die meisten Shops brauchen eines oder zwei davon, nicht alle. Ein guter Experte sagt Ihnen, welche und in welcher Reihenfolge.</p>"),
  ("Was sollten Sie fragen, bevor Sie jemanden beauftragen?", "<ul><li><strong>Kann ich Shops sehen, an denen Sie gearbeitet haben?</strong> Öffnen Sie die Live-Seiten und urteilen Sie selbst.</li><li><strong>Was genau bekomme ich, und bis wann?</strong> Lassen Sie sich Umfang, Zeitplan und Zahl der Korrekturrunden schriftlich geben.</li><li><strong>Wem gehören der Shop und die Konten?</strong> Sie sollten auf Ihren Namen laufen, und der Experte sollte über Collaborator-Zugang arbeiten, nie mit Ihrem Passwort.</li><li><strong>Wie laufen Zahlung und Änderungen?</strong> Achten Sie auf eine klare Struktur aus Anzahlung und Meilensteinen.</li><li><strong>Was passiert nach dem Start?</strong> Fragen Sie, welche Betreuung enthalten ist und was extra kostet.</li></ul>"),
  ("Welche Warnsignale gibt es?", "<ul><li>Garantierte Verkäufe, Rankings oder eine feste Umsatzsteigerung. Das kann niemand ehrlich versprechen.</li><li>Keine Live-Beispiele oder Beispiele, die der Anbieter nicht erklären kann.</li><li>Ein Preis ohne schriftlichen Umfang.</li><li>Die Bitte um Ihr Shopify-Passwort statt um Collaborator-Zugang.</li><li>Druck, sich noch heute zu entscheiden.</li></ul><p>Für einen genaueren Vergleich lesen Sie <a href=\"{p}de/blog/shopify-agentur-oder-freelancer/\">Shopify Agentur oder Freelancer</a> und probieren Sie den <a href=\"{p}shopify-cost-calculator.html\" hreflang=\"en\" lang=\"en\">Shopify-Kostenrechner</a> (Englisch), um typische Preisspannen zu sehen.</p>"),
  ("So arbeiten wir", "<p>Sie senden uns Ihren Shop-Link und Ihre Ziele. Wir schauen uns Ihren Shop an und senden ein Festpreis-Angebot mit schriftlichem Umfang, damit Sie wissen, wofür Sie zahlen. Die Arbeit beginnt nach einer Anzahlung, Sie erhalten Korrekturrunden, und wir garantieren keine Verkäufe oder Rankings. Die Ergebnisse hängen von Ihrem Produkt, Ihrem Traffic und Ihrem Markt ab. Sie können mit dem <a href=\"{p}audit.html\" hreflang=\"en\" lang=\"en\">kostenlosen Store-Audit</a> (Englisch) beginnen, um zu sehen, wo Ihr Shop steht, oder uns direkt <a href=\"{p}de/kontakt/\">kontaktieren</a>.</p>"),
  ("Shops in unserem Portfolio", _stores_de([("D42 Multiverse", "https://d42multiverse-shop.com/", "Streetwear"), ("WEARELUXE", "https://weareluxe.shop/", "Unisex-Mode"), ("Aerosoul", "https://aerosoul.co.uk/", "Mode"), ("Farmyard Fine Dining", "https://farmyardfinedining.com/", "Food und Getränke"), ("Mewyoo", "https://mewyoo.com/", "Tierbedarf")])),
  _PRICE_DE],
 [("Was kostet es, einen Shopify-Experten zu beauftragen?", "Das hängt von der Arbeit ab. Unsere Store-Launch-Pakete sind einmalige Projekte: Starter ab 500 US-Dollar, Growth ab 1.500 US-Dollar und Premium ab 5.000 US-Dollar. Growth-Marketing-Pläne beginnen bei 2.000 US-Dollar pro Monat. Nachdem wir Ihren Shop und Ihre Ziele gesehen haben, erhalten Sie ein Festpreis-Angebot."),
  ("Sollte ich einen Shopify-Experten oder eine Agentur beauftragen?", "Ein einzelner Experte passt oft zu einer klaren, begrenzten Aufgabe und bietet direkten Kontakt. Eine Agentur passt zu großen Projekten, die viele Fähigkeiten brauchen. Vergleichen Sie bei jedem denselben Umfang, Zeitplan und Support."),
  ("Woran erkenne ich, ob ein Shopify-Experte gut ist?", "Prüfen Sie Live-Shops, an denen er gearbeitet hat, lassen Sie sich einen schriftlichen Umfang und Zeitplan geben, und seien Sie vorsichtig bei garantierten Ergebnissen oder der Bitte um Ihr Passwort."),
  ("Brauchen Sie Zugang zu meinem Shop?", "Für Arbeit an einem bestehenden Shop nutzen wir den Collaborator-Zugang von Shopify, den Sie jederzeit entfernen können. Ihr Passwort brauchen wir nie."),
  ("Wie schnell können Sie anfangen?", "Nachdem Sie das Angebot angenommen und die Anzahlung geleistet haben. Der Zeitpunkt hängt von unserer aktuellen Auslastung und der Projektgröße ab, und die Termine nennen wir Ihnen im Angebot.")]),
]

