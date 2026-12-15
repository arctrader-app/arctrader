#!/usr/bin/env python3
"""Build the Hungarian landing page (hu/index.html) from the English one (index.html).

Run from the repository root after every change to index.html:

    python3 _tools/build-hu.py

Every English text below must appear in index.html exactly as written. If you change a
sentence on the English page, the script stops and names the text it could not find:
update that pair here (English + Hungarian) and run it again. Images, videos, item names
and the in-app badges (GOOD BUY, BAD BUY ...) stay English on purpose.

The _tools folder starts with "_", so GitHub Pages does not publish it.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "index.html")
OUT = os.path.join(ROOT, "hu", "index.html")

# (English, Hungarian[, how many times the English text appears]). Order matters only
# where one English text contains another: put the longer one first.
T = [
    # ---------- <head> ----------
    ('<html lang="en">', '<html lang="hu">'),
    ('<title>ArcTrader: ARC Raiders Trading Tool and Price Checker for MetaForge (free)</title>',
     '<title>ArcTrader: ingyenes ARC Raiders kereskedő eszköz és árellenőrző a MetaForge-hoz</title>'),
    ('<meta name="description" content="Free ARC Raiders trading add-on for MetaForge: live item prices, a good buy / bad buy check on every listing, blueprint price history, sniper alerts and trade chat.">',
     '<meta name="description" content="Ingyenes ARC Raiders kereskedő bővítmény a MetaForge-hoz: élő tárgyárak, jó vétel / rossz vétel jelzés minden hirdetésnél, blueprint ártörténet, sniper riasztások és trade chat.">'),
    ('<link rel="canonical" href="https://arctrader.app/">', '<link rel="canonical" href="https://arctrader.app/hu/">'),
    ('<meta property="og:type" content="website">', '<meta property="og:type" content="website">\n<meta property="og:locale" content="hu_HU">\n<meta property="og:locale:alternate" content="en_US">'),
    ('<meta property="og:title" content="ArcTrader for MetaForge: ARC Raiders trading tool">',
     '<meta property="og:title" content="ArcTrader a MetaForge-hoz: ARC Raiders kereskedő eszköz">'),
    ('<meta property="og:description" content="Live market prices, best deals, price history, sniper alerts and trade chat for ARC Raiders trading on MetaForge. Free add-on for Chrome &amp; Firefox.">',
     '<meta property="og:description" content="Élő piaci árak, legjobb ajánlatok, ártörténet, sniper riasztások és trade chat az ARC Raiders kereskedéshez a MetaForge-on. Ingyenes bővítmény Chrome-hoz és Firefoxhoz.">'),
    ('<meta property="og:url" content="https://arctrader.app/">', '<meta property="og:url" content="https://arctrader.app/hu/">'),
    ('content="ArcTrader: your trading desk for the MetaForge Marketplace. Free browser add-on for Chrome and Firefox."',
     'content="ArcTrader: a kereskedőasztalod a MetaForge piachoz. Ingyenes böngészőbővítmény Chrome-hoz és Firefoxhoz."'),
    ('"description": "Free ARC Raiders trading tool for MetaForge: live market prices, a price check on every listing (blueprints, materials, weapons), best deals, price history, sniper alerts, trade chat and profit tracker.",',
     '"description": "Ingyenes ARC Raiders kereskedő eszköz a MetaForge-hoz: élő piaci árak, árellenőrzés minden hirdetésnél (blueprintek, nyersanyagok, fegyverek), legjobb ajánlatok, ártörténet, sniper riasztások, trade chat és profitkövető.",\n  "inLanguage": "hu",'),
    ('"url": "https://arctrader.app/",\n  "downloadUrl"', '"url": "https://arctrader.app/hu/",\n  "downloadUrl"'),
    ('"name": "ArcTrader",\n  "url": "https://arctrader.app/"', '"name": "ArcTrader",\n  "inLanguage": ["en", "hu"],\n  "url": "https://arctrader.app/"'),

    # ---------- top bar ----------
    ('<details class="lang"><summary aria-label="Language: English"><span class="fl fl-gb"></span><span class="lc">EN</span><svg class="car" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5L5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></summary><div class="lmenu"><a href="./" hreflang="en" lang="en" aria-current="page"><span class="fl fl-gb"></span>English</a><a href="hu/" hreflang="hu" lang="hu" data-goatcounter-click="lang-hu" data-goatcounter-title="Switch to Hungarian"><span class="fl fl-hu"></span>Magyar</a></div></details>',
     '<details class="lang"><summary aria-label="Nyelv: magyar"><span class="fl fl-hu"></span><span class="lc">HU</span><svg class="car" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5L5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></summary><div class="lmenu"><a href="../" hreflang="en" lang="en" data-goatcounter-click="lang-en" data-goatcounter-title="Switch to English"><span class="fl fl-gb"></span>English</a><a href="./" hreflang="hu" lang="hu" aria-current="page"><span class="fl fl-hu"></span>Magyar</a></div></details>'),
    ('<div class="links"><a href="#features">Features</a><a href="#video">Video</a><a href="#start">Get started</a><a href="#faq">FAQ</a><a href="guides/">Guides</a></div>',
     '<div class="links"><a href="#features">Funkciók</a><a href="#video">Videó</a><a href="#start">Kezdés</a><a href="#faq">GYIK</a><a href="guides/">Útmutatók</a></div>'),
    ('data-contact="cbox" aria-expanded="false" aria-controls="cbox">Contact</button>',
     'data-contact="cbox" aria-expanded="false" aria-controls="cbox">Kapcsolat</button>'),
    ('role="dialog" aria-label="Contact" hidden><span>Questions, bugs or ideas? Write to us:</span>',
     'role="dialog" aria-label="Kapcsolat" hidden><span>Kérdésed, hibát találtál vagy van egy ötleted? Írj nekünk:</span>'),
    ('>Copy address</button>', '>Cím másolása</button>'),
    ('<span class="nav-coffee-t"> Buy me a coffee</span>', '<span class="nav-coffee-t"> Hívj meg egy kávéra</span>'),
    ('<span class="nav-get-t">Add to Chrome</span>',
     '<span class="nav-get-t"><span class="hu-long">Hozzáadás a Chrome-hoz</span><span class="hu-short">Telepítés</span></span>'),

    # ---------- hero ----------
    ('<span class="tag"><s></s>ARC Raiders &middot; trading tool<s></s></span>',
     '<span class="tag"><s></s>ARC Raiders &middot; kereskedő eszköz<s></s></span>'),
    ('<h1 id="h1"><span class="w">Every</span> <span class="w">piece</span> <span class="w">of</span> <span class="w">the</span> <span class="w mf"><a class="mfl" href="https://metaforge.app/arc-raiders" target="_blank" rel="noopener" title="Open MetaForge">MetaForge<sup class="arr" aria-hidden="true">↗</sup></a></span> <span class="w">market.</span> <span class="w"><span class="grad">Together.</span></span></h1>',
     '<h1 id="h1"><span class="w">A</span> <span class="w mf"><a class="mfl" href="https://metaforge.app/arc-raiders" target="_blank" rel="noopener" title="MetaForge megnyitása">MetaForge<sup class="arr" aria-hidden="true">↗</sup></a></span> <span class="w">Market</span> <span class="w">minden</span> <span class="w">darabja.</span> <span class="w"><span class="grad">Egy helyen,</span></span> <span class="w"><span class="grad">letisztultan.</span></span></h1>'),
    ('<p class="lead">Back from <b class="top">topside</b> with a full stash? MetaForge is where Raiders buy and sell their loot. ArcTrader sits on top of it and tells you, at a glance, <b>which offers are a good deal</b> and which ones to skip.</p>',
     '<p class="lead">Teli stash-sel jöttél vissza a <b class="top">felszínről</b>? A MetaForge-on adják-veszik a Raiderek a zsákmányt. Az ArcTrader erre épül, és egy pillantással megmutatja, <b>melyik ajánlat jó üzlet</b>, és melyiket hagyd ki.</p>'),
    ('<img src="img/chrome.svg" alt="" width="22" height="22">Add to Chrome</a>',
     '<img src="img/chrome.svg" alt="" width="22" height="22">Hozzáadás a Chrome-hoz</a>'),
    ('<span class="ff-label">Add to Firefox</span>', '<span class="ff-label">Hozzáadás a Firefoxhoz</span>'),
    ('<span class="note">Works with your free MetaForge account &middot; ',
     '<span class="note">Az ingyenes MetaForge-fiókoddal működik &middot; '),
    ('text-underline-offset:3px">Android phones soon</a>', 'text-underline-offset:3px">hamarosan Android telefonon is</a>'),
    ('<span class="fan">Fan-made for ARC Raiders players &middot; not affiliated with Embark Studios or MetaForge</span>',
     '<span class="fan">Rajongói eszköz ARC Raiders játékosoknak &middot; nem áll kapcsolatban az Embark Studiosszal és a MetaForge-dzsal</span>'),

    # ---------- features ----------
    ('<span class="vk">Take the tour</span><h2>Everything it does.</h2><p class="sub">Real screens from ArcTrader, explained in plain words.</p>',
     '<span class="vk">Nézz körül</span><h2>Minden, amit tud.</h2><p class="sub">Valódi képek az ArcTraderből, egyszerűen elmagyarázva.</p>'),
    ('<span class="fk">Live market</span><h3>Every MetaForge listing, live.</h3>',
     '<span class="fk">Élő piac</span><h3>Minden MetaForge hirdetés, élőben.</h3>'),
    ('<span>One fast table that refreshes on its own every few seconds.</span>',
     '<span>Egy gyors táblázat, ami pár másodpercenként magától frissül.</span>'),
    ('<span>Each price next to what the item sold for over the last day and the last five days.</span>',
     '<span>Minden ár mellett látod, mennyiért kelt el a tárgy az elmúlt napban és az elmúlt öt napban.</span>'),
    ('<span>A green dot shows who is online to trade right now.</span>',
     '<span>Zöld pötty mutatja, ki van épp online és kereskedne.</span>'),
    ('alt="ArcTrader Live market"', 'alt="ArcTrader élő piac"'),
    ('<b>New listing</b>&nbsp;Wolfpack Blueprint', '<b>Új hirdetés</b>&nbsp;Wolfpack Blueprint'),
    ('<span class="fk">Deals &amp; flags</span><h3>Real deals. Fake prices flagged.</h3>',
     '<span class="fk">Ajánlatok és jelzések</span><h3>Valódi alkuk. A kamu árak megjelölve.</h3>'),
    ('<span>Good buy or bad buy: every listing is compared to its usual price.</span>',
     '<span>Jó vétel vagy rossz vétel: minden hirdetést összevet a szokásos árral.</span>'),
    ('<span>Unrealistic prices are flagged and left out of deals.</span>',
     '<span>A valószerűtlen árakat megjelöli, és kihagyja az ajánlatok közül.</span>'),
    ('<span>Vendor flips: items listed for less than the in-game vendor pays.</span>',
     '<span>Vendor flip: olyan tárgyak, amiket olcsóbban hirdetnek, mint amennyit a játékbeli kereskedő fizet értük.</span>'),
    ('alt="ArcTrader Deals &amp; flags"', 'alt="ArcTrader ajánlatok és jelzések"'),
    ('<b>&minus;37%</b>&nbsp;vs usual price', '<b>&minus;37%</b>&nbsp;a szokásos árhoz képest'),
    ('<span class="fk">Sniper alerts</span><h3>It watches. You get the ping.</h3>',
     '<span class="fk">Sniper riasztások</span><h3>Ő figyel. Te kapod a jelzést.</h3>'),
    ("<span>Pick the items you're hunting for.</span>", '<span>Válaszd ki, milyen tárgyakra vadászol.</span>'),
    ('<span>A sound and a pop-up the moment a cheap one is listed.</span>',
     '<span>Hang és felugró ablak abban a pillanatban, amikor valaki olcsón meghirdeti.</span>'),
    ('<span>Open the trade straight from the alert.</span>', '<span>A riasztásból egyből megnyithatod az üzletet.</span>'),
    ('alt="ArcTrader Sniper alerts"', 'alt="ArcTrader sniper riasztások"'),
    ('<b>Jupiter for 520</b><small>46% under the usual price</small>',
     '<b>Jupiter 520-ért</b><small>46%-kal a szokásos ár alatt</small>'),
    ('<span class="fk">Trade chat</span><h3>Deal it out next to the market.</h3>',
     '<span class="fk">Trade chat</span><h3>Alkudj anélkül, hogy elhagynád a piacot.</h3>'),
    ('<span>Your MetaForge messages, live, with sound alerts.</span>',
     '<span>A MetaForge üzeneteid élőben, hangjelzéssel.</span>'),
    ('<span>See when you and the other trader have locked in.</span>',
     '<span>Látod, mikor zártátok le (lock in) az üzletet te és a másik fél.</span>'),
    ('<span>Their Embark ID shows up once both sides lock in.</span>',
     '<span>A másik fél Embark ID-ja akkor jelenik meg, amikor mindketten lezártátok.</span>'),
    ('alt="ArcTrader Trade chat"', 'alt="ArcTrader trade chat"'),
    ('<b>Both locked in</b>&nbsp;Embark ID shown', '<b>Mindketten lezártátok</b>&nbsp;Embark ID látható'),
    ('<span class="fk">Inventory</span><h3>Your stash, sorted out.</h3>',
     '<span class="fk">Inventory</span><h3>A stashed, rendben.</h3>'),
    ('<span>Quest items are marked, so you keep what you still need.</span>',
     '<span>A küldetéstárgyak meg vannak jelölve, így megtartod, ami még kell.</span>'),
    ('<span>Sell it or recycle it? Market and vendor value side by side.</span>',
     '<span>Eladod vagy szétszeded? A piaci és a kereskedői érték egymás mellett.</span>'),
    ('<span>List an item on MetaForge in a click.</span>', '<span>Egy kattintással meghirdetheted a MetaForge-on.</span>'),
    ('<span>Needs your stash linked to MetaForge (with their MetaForge Bridge app).</span>',
     '<span>Ehhez a stashedet össze kell kapcsolnod a MetaForge-dzsal (a MetaForge Bridge alkalmazással).</span>'),
    ('alt="ArcTrader Inventory"', 'alt="ArcTrader inventory"'),
    ('<b>Quest item</b>&nbsp;keep it', '<b>Küldetéstárgy</b>&nbsp;tartsd meg'),
    ('<span class="fk">Sell to buyers</span><h3>Buyers paying more than the market.</h3>',
     '<span class="fk">Eladás vevőknek</span><h3>Vevők, akik többet fizetnek a piacnál.</h3>'),
    ('<span>Buy requests for items you already own.</span>', '<span>Vételi kérések olyan tárgyakra, amik már megvannak neked.</span>'),
    ('<span>Best extra profit first.</span>', '<span>Elöl a legnagyobb extra haszon.</span>'),
    ('<span>Updates with every market refresh.</span>', '<span>Minden piacfrissítéssel újraszámol.</span>'),
    ('alt="ArcTrader Sell to buyers"', 'alt="ArcTrader eladás vevőknek"'),
    ('<b style="color:#5be39a">+166 seeds</b>&nbsp;above the usual price', '<b style="color:#5be39a">+166 Seeds</b>&nbsp;a szokásos ár felett'),
    ('<span class="fk">Price trends</span><h3>Know when to buy.</h3>',
     '<span class="fk">Ártrendek</span><h3>Tudd, mikor érdemes venni.</h3>'),
    ('<span>Charts from one day to three months for every item.</span>',
     '<span>Grafikonok egy naptól három hónapig, minden tárgyra.</span>'),
    ('<span>Sell and buy prices on one chart.</span>', '<span>Eladási és vételi árak egy grafikonon.</span>'),
    ('<span>See what time of day most listings go up.</span>', '<span>Látod, napközben mikor kerül fel a legtöbb hirdetés.</span>'),
    ('alt="ArcTrader Price trends"', 'alt="ArcTrader ártrendek"'),
    ('&nbsp;since Sep 10</div>', '&nbsp;szept. 10. óta</div>'),
    ('<div class="also rv"><span>Profit tracker</span><span>My listings</span><span>Trade calculators</span><span>Dark &amp; light theme</span><span>Phone layout</span><span>New items show up on their own</span></div>',
     '<div class="also rv"><span>Profitkövető</span><span>Saját hirdetéseim</span><span>Csere-kalkulátorok</span><span>Sötét és világos téma</span><span>Telefonos nézet</span><span>Az új tárgyak maguktól megjelennek</span></div>'),

    # ---------- MetaForge + ArcTrader strip ----------
    ('<h3>MetaForge shows the listings.<br><span class="adg">ArcTrader tells you which are <span style="white-space:nowrap">worth it.</span></span></h3>',
     '<h3>A MetaForge megmutatja a hirdetéseket.<br><span class="adg">Az ArcTrader megmondja, melyik <span style="white-space:nowrap">éri meg.</span></span></h3>'),
    ('</svg>Good buy or bad buy</li>', '</svg>Jó vagy rossz vétel</li>'),
    ('</svg>Fake prices flagged</li>', '</svg>Kamu árak megjelölve</li>'),
    ('</svg>Sniper alerts</li>', '</svg>Sniper riasztások</li>'),
    ('</svg>Sell to buyers</li>', '</svg>Eladás vevőknek</li>'),
    ('</svg>Profit tracker</li>', '</svg>Profitkövető</li>'),
    ('</svg>Price trends</li>', '</svg>Ártrendek</li>'),

    # ---------- video ----------
    ('<span class="vk">&#9654; 1 minute</span><h2>See it in action.</h2><p class="sub">The whole add-on in one minute: live market, deals, sniper, chat and more.</p>',
     '<span class="vk">&#9654; 1 perc</span><h2>Nézd meg működés közben.</h2><p class="sub">Az egész bővítmény egy percben: élő piac, ajánlatok, sniper, chat és még sok más. (A videó angol nyelvű.)</p>'),
    ('aria-label="ArcTrader in one minute"', 'aria-label="Az ArcTrader egy percben"'),
    ('<span>&#9654;</span>Watch the video</button>', '<span>&#9654;</span>Videó lejátszása</button>'),

    # ---------- floating phone card ----------
    ('<b id="fp-t">Console on? Trade from the couch.</b><small id="fp-s">Phone version coming to Firefox for Android.</small>',
     '<b id="fp-t">Konzolozol? Kereskedj a kanapéról.</b><small id="fp-s">Hamarosan telefonon is, Firefox for Androidon.</small>'),
    ('aria-label="Hide">&times;</button>', 'aria-label="Elrejtés">&times;</button>'),

    # ---------- promise ----------
    ('<div><span></span>Free.</div><div><span></span>No ads.</div><div><span></span>No tracking.</div>',
     '<div><span></span>Ingyenes.</div><div><span></span>Nincs reklám.</div><div><span></span>Nincs követés.</div>'),
    ('<p class="sub">Works with your own MetaForge login. A coffee now and then keeps it going.</p>',
     '<p class="sub">A saját MetaForge-belépéseddel működik. Egy-egy kávé segít, hogy fennmaradjon.</p>'),

    # ---------- steps ----------
    ('>Ready in a minute.</h2>', '>Egy perc, és kész.</h2>'),
    ('<h3>Free MetaForge account</h3><p>Already have one? Skip it. ',
     '<h3>Ingyenes MetaForge-fiók</h3><p>Már van? Ugord át. '),
    ('data-goatcounter-title="Register on MetaForge (steps)">Register free &#8599;</a>',
     'data-goatcounter-title="Register on MetaForge (steps)">Ingyenes regisztráció &#8599;</a>'),
    ('<h3>Add ArcTrader</h3><p>One click from the store.</p>',
     '<h3>Add hozzá az ArcTradert</h3><p>Egy kattintás az áruházban.</p>'),
    ('<h3>Trade smarter</h3><p>Good deals light up on their own.</p>',
     '<h3>Kereskedj okosabban</h3><p>A jó ajánlatok maguktól kiemelkednek.</p>'),

    # ---------- FAQ ----------
    ('>Questions.</h2>', '>Kérdések.</h2>'),
    ('<summary>Is ArcTrader free?</summary><p>Yes, completely. No ads, nothing locked behind a paywall. If it saves you time or earns you a few extra coins, a coffee is always appreciated.</p>',
     '<summary>Ingyenes az ArcTrader?</summary><p>Igen, teljesen. Nincs reklám, semmi nincs fizetőfal mögé zárva. Ha időt spórolsz vele, vagy hoz pár extra coint, egy kávénak mindig örülünk.</p>'),
    ("<summary>Do I need a MetaForge account?</summary><p>Not for browsing. The market, deals, price history and sniper work straight away. For your inventory, listings, Trade Chat and Profit Tracker, ArcTrader uses the MetaForge account you're logged in to. No account yet? ",
     '<summary>Kell hozzá MetaForge-fiók?</summary><p>Böngészéshez nem. A piac, az ajánlatok, az ártörténet és a sniper azonnal működik. Az inventoryhoz, a hirdetéseidhez, a Trade Chathez és a Profitkövetőhöz az ArcTrader azt a MetaForge-fiókot használja, amivel be vagy jelentkezve. Még nincs fiókod? '),
    ('data-goatcounter-title="Register on MetaForge (FAQ)">Registering on MetaForge</a> is free (Login, then Register on their site). ArcTrader itself has no account. The <a href="privacy-policy.html">privacy policy</a> has the details.</p>',
     'data-goatcounter-title="Register on MetaForge (FAQ)">A MetaForge regisztráció</a> ingyenes (az oldalukon Login, majd Register). Magához az ArcTraderhez nincs fiók. A részletek az <a href="privacy-policy.html">adatvédelmi tájékoztatóban</a> vannak (angolul).</p>'),
    ('<summary>Does it work in Firefox?</summary><p id="ff-faq">A Firefox version is on its way. The Firefox buttons on this page will switch on as soon as it\'s out.</p>',
     '<summary>Működik Firefoxban?</summary><p id="ff-faq">A Firefox-verzió úton van. Az oldalon lévő Firefox gombok azonnal működni kezdenek, amint megjelenik.</p>'),
    ('<summary>Does it work on my phone?</summary><p id="android-faq"><span id="and-faq-yes">Yes</span>, with its own phone layout and a bottom menu. <b>Android:</b> install Firefox from Google Play, then add ArcTrader from <a href="https://addons.mozilla.org/android/addon/arctrader/">Firefox Add-ons</a>. <b>iPhone:</b> install the free <a href="https://apps.apple.com/app/orion-browser-by-kagi/id1484498200">Orion browser</a> from the App Store, open <a href="https://addons.mozilla.org/firefox/addon/arctrader/">ArcTrader on Firefox Add-ons</a> in Orion and add it there. (Safari, Chrome and Firefox on iPhone can\'t run add-ons.)</p>',
     '<summary>Működik a telefonomon?</summary><p id="android-faq"><span id="and-faq-yes">Igen</span>, saját telefonos nézettel és alsó menüvel. <b>Android:</b> telepítsd a Firefoxot a Google Playből, aztán add hozzá az ArcTradert a <a href="https://addons.mozilla.org/android/addon/arctrader/">Firefox Add-ons</a> oldalról. <b>iPhone:</b> telepítsd az ingyenes <a href="https://apps.apple.com/app/orion-browser-by-kagi/id1484498200">Orion böngészőt</a> az App Store-ból, nyisd meg benne az <a href="https://addons.mozilla.org/firefox/addon/arctrader/">ArcTrader Firefox Add-ons oldalát</a>, és add hozzá onnan. (iPhone-on a Safari, a Chrome és a Firefox nem futtat bővítményeket.)</p>'),
    ("<summary>Is it official?</summary><p>No. ArcTrader is a fan-made tool and isn't made by or affiliated with MetaForge or Embark Studios. All the market data comes from MetaForge, and they deserve the credit for it.</p>",
     '<summary>Hivatalos?</summary><p>Nem. Az ArcTrader rajongói eszköz, nem a MetaForge vagy az Embark Studios készítette, és nem is áll kapcsolatban velük. Minden piaci adat a MetaForge-ról jön, az érdem az övék.</p>'),
    ('<summary>Found a bug or have an idea?</summary><p>Hit the Contact button to copy our address, or write to raidertraiders@gmail.com. Every message gets read.</p>',
     '<summary>Hibát találtál, vagy van egy ötleted?</summary><p>A Kapcsolat gombbal kimásolhatod a címünket, vagy írj a raidertraiders@gmail.com címre (magyarul is). Minden üzenetet elolvasunk.</p>'),

    # ---------- guides (the guides themselves stay English) ----------
    ('>Trading guides.</h2>', '>Kereskedési útmutatók.</h2>'),
    ('max-width:640px">Free guides for ARC Raiders trading on MetaForge. Useful with or without the add-on.</p>',
     'max-width:640px">Ingyenes útmutatók az ARC Raiders kereskedéshez a MetaForge-on, bővítménnyel vagy anélkül is hasznosak.</p>'),
    ('<b>MetaForge trading guide</b><span>How listings, Seeds, lock-in and Embark IDs work, plus tips for better prices.</span>',
     '<b>MetaForge kereskedési útmutató</b><span>Hogyan működnek a hirdetések, a Seeds, a lock-in és az Embark ID, plusz tippek a jobb árakhoz.</span>'),
    ('<b>How to trade safely</b><span>The in-raid handoff, who drops first, common scams and a checklist.</span>',
     '<b>Biztonságos kereskedés</b><span>Átadás raid közben, ki dob előbb, gyakori átverések és egy ellenőrzőlista.</span>'),
    ('<b>What is a blueprint worth?</b><span>Five checks to price any blueprint before you buy or sell.</span>',
     '<b>Mennyit ér egy blueprint?</b><span>Öt ellenőrzés, amivel bármelyik blueprintet beárazhatod, mielőtt veszel vagy eladsz.</span>'),
    ('<i>Read guide &rarr;</i>', '<i>Elolvasom &rarr;</i>', 3),
    ('<p class="gall"><a href="guides/">All guides</a></p>', '<p class="gall"><a href="guides/">Összes útmutató</a></p>'),

    # ---------- footer ----------
    ('<span>ArcTrader is an unofficial fan tool, not made by or affiliated with MetaForge or Embark Studios. Market data from <a href="https://metaforge.app/arc-raiders">MetaForge</a>. ARC Raiders and all related names and images are trademarks of their respective owners. &middot; <a href="guides/">Trading guides</a> &middot; <a href="privacy-policy.html">Privacy policy</a> &middot; Contact: ',
     '<span>Az ArcTrader nem hivatalos rajongói eszköz, nem a MetaForge vagy az Embark Studios készítette, és nem is áll kapcsolatban velük. Piaci adatok: <a href="https://metaforge.app/arc-raiders">MetaForge</a>. Az ARC Raiders és a hozzá kapcsolódó nevek és képek a jogtulajdonosaik védjegyei. &middot; <a href="guides/">Kereskedési útmutatók</a> &middot; <a href="privacy-policy.html">Adatvédelem</a> &middot; Kapcsolat: '),
    ('data-copy="raidertraiders@gmail.com">Copy</button></span></footer>', 'data-copy="raidertraiders@gmail.com">Másolás</button></span></footer>'),

    # ---------- texts set by the page scripts ----------
    ("b.textContent = 'Copied \\u2713';", "b.textContent = 'Kimásolva \\u2713';"),
    ('a.title = "The Firefox version is coming soon";', 'a.title = "A Firefox-verzió hamarosan érkezik";'),
    ("'Firefox Add-ons <small>soon</small>' : 'Firefox <small>soon</small>'",
     "'Firefox Add-ons <small>hamarosan</small>' : 'Firefox <small>hamarosan</small>'"),
    ('nb.querySelector(".nav-get-t").textContent = "Add to Firefox";',
     'nb.querySelector(".nav-get-t").innerHTML = \'<span class="hu-long">Hozzáadás a Firefoxhoz</span><span class="hu-short">Telepítés</span>\';'),
    ("innerHTML = 'Yes. Get it from <a href=\"' + amo + '\">Firefox Add-ons</a>.';",
     "innerHTML = 'Igen. Töltsd le a <a href=\"' + amo + '\">Firefox Add-ons</a> oldalról.';"),
    ('textContent = "on Android and iPhone too";', 'textContent = "Androidon és iPhone-on is";'),
    ('document.getElementById("fp-t").textContent = "Console on? Trade from the couch.";',
     'document.getElementById("fp-t").textContent = "Konzolozol? Kereskedj a kanapéról.";'),
    ('textContent = "Android: Firefox. iPhone: Orion browser.";', 'textContent = "Android: Firefox. iPhone: Orion böngésző.";'),
    ('"Very soon"', '"Nagyon hamarosan"'),
    ("textContent = 'usual price ' + d[2];", "textContent = 'szokásos ár ' + d[2];"),
]

# Long Hungarian button text gets a short version on small screens.
EXTRA_CSS = """/* Hungarian page only: short top-bar button text on narrow screens */
.hu-short { display:none; }
@media (max-width:1100px) { .nav-get .hu-long { display:none; } .nav-get .hu-short { display:inline; } }
"""


def main():
    s = open(SRC, encoding="utf-8").read()
    missing = []
    for row in T:
        en, hu = row[0], row[1]
        n = row[2] if len(row) > 2 else 1
        c = s.count(en)
        if c != n:
            missing.append((c, n, en))
            continue
        s = s.replace(en, hu)
    if missing:
        for c, n, en in missing:
            print("NOT FOUND (found %d, expected %d): %s" % (c, n, en[:140]), file=sys.stderr)
        print("\nUpdate these English texts in _tools/build-hu.py, then run it again.", file=sys.stderr)
        sys.exit(1)

    # Paths: the Hungarian page lives one folder deeper (/hu/). Links to guides/ stay
    # relative, so they open the Hungarian guides in /hu/guides/ (_tools/build-hu-guides.py).
    s = re.sub(r'((?:src|href|poster)=")(img/|video/|privacy-policy\.html|analytics\.js)', r'\1../\2', s)
    s = s.replace('url("fonts/', 'url("../fonts/')
    s = s.replace('.src = "img/', '.src = "../img/').replace("`img/", "`../img/")
    s = s.replace("</style>", EXTRA_CSS + "</style>", 1)
    s = s.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n<!-- GENERATED by _tools/build-hu.py from ../index.html. Do not edit by hand: change the script and run it again. -->", 1)

    # Safety net: no English-only relative path left behind.
    left = [u for u in re.findall(r'(?:src|href|poster)="(?!\.\./|https?:|#|\./|mailto:|data:|\')([^"]+)"', s) if not u.startswith('guides/')]
    if left:
        print("Relative paths not rewritten:", left, file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(s)
    print("Wrote", os.path.relpath(OUT, ROOT), "(%d translations)" % len(T))


if __name__ == "__main__":
    main()
