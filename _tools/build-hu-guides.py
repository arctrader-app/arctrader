#!/usr/bin/env python3
"""Build the Hungarian trading guides (hu/guides/...) .

Run from the repository root:   python3 _tools/build-hu-guides.py

The Hungarian guide texts live in this file (ARTICLES below). They are a translation of
the English guides in guides/, kept by hand: when an English guide gets new content,
add the same to its Hungarian article here and run the script again. The page frame
(top bar, footer, search-engine data) is generated, so it always matches the English pages.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "https://chromewebstore.google.com/detail/clpgeodkckfminmklikdnkjnplhoankb"
SITE = "https://arctrader.app/"

# slug "" = the guides hub page
PAGES = [
    {
        "slug": "",
        "title": "ARC Raiders kereskedési útmutatók: MetaForge, árak és biztonságos csere | ArcTrader",
        "desc": "Ingyenes ARC Raiders kereskedési útmutatók: hogyan működik a kereskedés a MetaForge-on, hogyan árazz be egy blueprintet, és hogyan adj át tárgyakat biztonságosan, átverés nélkül.",
        "og": "ARC Raiders kereskedési útmutatók",
        "crumb": "Útmutatók",
    },
    {
        "slug": "metaforge-trading-guide/",
        "title": "MetaForge kereskedési útmutató ARC Raidershez: hirdetések, Seeds és árak | ArcTrader",
        "desc": "Hogyan működik az ARC Raiders kereskedés a MetaForge-on: fiók és Bridge, Seeds, eladási és vételi hirdetések, tárgycserék, egy üzlet az elejétől a végéig, és tippek a jó árakhoz.",
        "og": "MetaForge kereskedési útmutató ARC Raidershez",
        "crumb": "MetaForge kereskedési útmutató",
    },
    {
        "slug": "how-to-trade-safely-in-arc-raiders/",
        "title": "Biztonságos kereskedés ARC Raidersben: átadás, átverések és ellenőrzőlista | ArcTrader",
        "desc": "Lépésről lépésre a biztonságos ARC Raiders cseréhez: megállapodás a MetaForge-on, lock-in és Embark ID, átadás raid közben, és a gyakori átverések elkerülése.",
        "og": "Biztonságos kereskedés ARC Raidersben",
        "crumb": "Biztonságos kereskedés",
    },
    {
        "slug": "arc-raiders-blueprint-value/",
        "title": "Mennyit ér egy blueprint ARC Raidersben? Blueprintek árazása a MetaForge-on | ArcTrader",
        "desc": "Hogyan árazz be ARC Raiders blueprinteket vétel vagy eladás előtt: medián, ártörténet, ritkaság, kereslet patchek után, és a hirdetési hibák, amik megtévesztik az embereket.",
        "og": "Mennyit ér egy blueprint ARC Raidersben?",
        "crumb": "Blueprint érték",
    },
]

META = '<p class="meta">Frissítve: 2026. december 12. &middot; ARC Raiders játékosok írták, akik sokat kereskednek a MetaForge-on &middot; <a href="{en}" hreflang="en">English version</a></p>'

ARTICLES = {}

ARTICLES[""] = '''<h1>ARC Raiders <span class="g">kereskedési útmutatók</span></h1>
<p class="lede">Közérthető útmutatók olyan játékosoktól, akik minden nap kereskednek a MetaForge-on. Nincs töltelék, csak ami működik.</p><div class="cards"><a class="card" href="metaforge-trading-guide/"><h2>MetaForge kereskedési útmutató ARC Raidershez</h2><p>Most kezdesz kereskedni? Hogyan működnek a hirdetések, a Seeds, a lock-in és az Embark ID, plusz tippek a jobb árakhoz.</p></a><a class="card" href="how-to-trade-safely-in-arc-raiders/"><h2>Biztonságos kereskedés ARC Raidersben</h2><p>Átadás raid közben, ki dob előbb, a gyakori átverések és egy ellenőrzőlista minden üzlethez.</p></a><a class="card" href="arc-raiders-blueprint-value/"><h2>Mennyit ér egy blueprint ARC Raidersben?</h2><p>Öt ellenőrzés, amivel bármelyik blueprintet beárazhatod vétel vagy eladás előtt, és a hirdetések, amik megtévesztik az embereket.</p></a></div>
'''

ARTICLES["metaforge-trading-guide/"] = '''<h1>MetaForge kereskedési útmutató ARC Raidershez</h1>
{meta}
<p class="lede">Az ARC Raiders játékosok közötti kereskedés nagy része a <a href="https://metaforge.app/arc-raiders">MetaForge</a>-on zajlik, ami egy közösségi oldal saját játékospiaccal. Ha egyszer megérted, hogyan működnek a hirdetések, a Seeds és a lock-in, gyors és elég biztonságos. Ez az útmutató végigvisz mindenen.</p>
<nav class="toc"><b>Ezen az oldalon</b><ol>
<li><a href="#start">Mire lesz szükséged</a></li>
<li><a href="#seeds">Seeds, a kereskedés pénzneme</a></li>
<li><a href="#listings">Eladási és vételi hirdetések, cserék</a></li>
<li><a href="#trade">Egy üzlet az elejétől a végéig</a></li>
<li><a href="#tips">Tippek a jobb árakhoz</a></li>
</ol></nav>

<h2 id="start">Mire lesz szükséged</h2>
<ul>
<li><b>Egy ingyenes MetaForge-fiók.</b> A piac böngészéséhez nem kell, de kereskedni csak fiókkal lehet.</li>
<li><b>Nem kötelező: MetaForge Bridge.</b> Ha összekapcsolod vele az ARC Raiders fiókodat (az összekapcsolás alatt fusson a Steam), a stashed megjelenik a MetaForge-on, és közvetlenül onnan hirdethetsz.</li>
</ul>

<h2 id="seeds">Seeds, a kereskedés pénzneme</h2>
<p>A MetaForge piacon az árak többnyire <b>Seeds</b>-ben vannak. A játékbeli kereskedők coinnal fizetnek, és a kereskedők között elterjedt ökölszabály: <b>1 Seed &asymp; 100 coin</b>. Ez két dologban segít:</p>
<ul>
<li><b>Vendor flip:</b> olyan hirdetés, ami olcsóbb annál, amit a kereskedő fizetne neked ugyanazért a tárgyért.</li>
<li><b>A kereskedői alsó határ:</b> ha a piaci ár alacsonyabb a kereskedői árnál, egyszerűen add el a kereskedőnek.</li>
</ul>

<h2 id="listings">Eladási és vételi hirdetések, cserék</h2>
<table>
<tr><th>Hirdetés típusa</th><th>Mit jelent</th><th>Te vagy</th></tr>
<tr><td>Eladási hirdetés (sell)</td><td>Valakinek van egy tárgya, és Seedset vagy tárgyakat kér érte.</td><td>A vevő</td></tr>
<tr><td>Vételi hirdetés (buy)</td><td>Valaki keres egy tárgyat, és Seedset vagy tárgyakat ajánl érte.</td><td>Az eladó, ha megvan neked</td></tr>
<tr><td>Tárgycsere</td><td>Tárgyat tárgyért, néha Seeds-szel kiegészítve.</td><td>Bármelyik fél</td></tr>
<tr><td>Ajánlatot vár (open to offers)</td><td>Nincs fix ár, tegyél ajánlatot a chatben.</td><td>Bármelyik fél</td></tr>
</table>
<p>Mindig olvasd el a mennyiséget és a leírást. Az ár lehet darabár vagy az egész stacké, és ez mindent megváltoztat.</p>
<figure><img src="{R}img/features/live.jpg" alt="Az ArcTrader élő MetaForge hirdetéseket mutat ARC Raiders tárgyakra, az árakat a mediánnal összevetve" loading="lazy" width="1280" height="800"><figcaption>MetaForge hirdetések az ArcTraderben, mindegyik összevetve a tárgy szokásos árával.</figcaption></figure>

<h2 id="trade">Egy üzlet az elejétől a végéig</h2>
<ol>
<li>Nyiss egy üzletet (trade) egy hirdetésen. Elindul egy egyeztetés saját chattel.</li>
<li>A chatben egyeztessétek a tárgyat, a mennyiséget, az árat és az időpontot.</li>
<li>Nézd meg a másik játékos értékeléseit.</li>
<li>Mindketten nyomjátok meg a <b>Lock In</b> gombot. Ezután a MetaForge megmutatja egymás <b>Embark ID</b>-ját.</li>
<li>Pontosan ezzel az ID-val jelöljétek be egymást a játékban, és egy raidben adjátok át a tárgyakat.</li>
<li>Jelöld késznek az üzletet, és írj értékelést.</li>
</ol>
<p>Az átadás a kockázatos rész. A <a href="../how-to-trade-safely-in-arc-raiders/">biztonságos kereskedés útmutató</a> leírja, ki dobjon előbb, hol találkozzatok, és milyen átverésekre figyelj.</p>

<h2 id="tips">Tippek a jobb árakhoz</h2>
<ul>
<li><b>A pár napos mediánhoz hasonlíts</b>, ne a legolcsóbb hirdetéshez. A teljes módszer a <a href="../arc-raiders-blueprint-value/">blueprint árazás</a> útmutatóban van.</li>
<li><b>Válaszolj gyorsan.</b> A vevők egyszerre több eladónak is írnak, és általában az első válaszoló kapja meg az üzletet.</li>
<li><b>Állítsd magad online-ra</b> a MetaForge-on, amikor készen állsz, hogy lássák, elérhető vagy.</li>
<li><b>Eladás előtt nézd meg a vételi hirdetéseket.</b> Lehet, hogy valaki már most többet fizetne a szokásos árnál.</li>
<li><b>A régi hirdetéseket frissítsd (bump)</b>, ne tegyél fel duplikátumokat.</li>
<li><b>Akkor kereskedj, amikor pörög a piac:</b> esténként és hétvégén.</li>
<li><b>Jegyezd fel, mennyit fizettél.</b> Könnyű azt hinni, hogy Seedset keresel, miközben valójában veszítesz.</li>
</ul>

<h2 id="faq">Gyors válaszok</h2>
<details><summary>Ingyenes a MetaForge?</summary><p>Igen, a MetaForge-fiók ingyenes, és a piacán kereskedni is az.</p></details>
<details><summary>Hivatalos a MetaForge?</summary><p>Nem. A MetaForge közösségi oldal, nem az Embark Studios üzemelteti. Az ArcTrader egy külön rajongói eszköz, ami a MetaForge-ra épül, és egyikkel sem áll kapcsolatban.</p></details>
<details><summary>Mi az a Seeds az ARC Raiders kereskedésben?</summary><p>A Seeds a fő pénznem, amiben a MetaForge piacon az árakat megadják. A kereskedők gyakran úgy számolnak, hogy 1 Seed nagyjából 100 játékbeli coin.</p></details>
'''

ARTICLES["how-to-trade-safely-in-arc-raiders/"] = '''<h1>Biztonságos kereskedés ARC Raidersben</h1>
{meta}
<p class="lede">Az ARC Raidersben nincs aukciósház, ezért a játékosok egy oldalon, például a MetaForge-on egyeznek meg, és egy raiden belül adják át a tárgyakat. A legtöbb kereskedő becsületes, de az átadásnál szoktak elcsúszni a dolgok. Így csinálhatod úgy, hogy ne veszítsd el a zsákmányodat.</p>
<nav class="toc"><b>Ezen az oldalon</b><ol>
<li><a href="#steps">Biztonságos üzlet lépésről lépésre</a></li>
<li><a href="#handoff">Az átadás raid közben</a></li>
<li><a href="#scams">Gyakori átverések és hogyan kerüld el őket</a></li>
<li><a href="#checklist">Ellenőrzőlista minden üzlet előtt</a></li>
</ol></nav>

<h2 id="steps">Biztonságos üzlet lépésről lépésre</h2>
<ol>
<li><b>Keress egy hirdetést a MetaForge-on, és nyiss üzletet.</b> Ezzel elindul egy egyeztetés saját chattel. Az egész beszélgetés maradjon ott, ne máshol privát üzenetekben.</li>
<li><b>Mindenben írásban állapodjatok meg.</b> Tárgy, pontos mennyiség, ár és egy időpont, amikor mindketten tudtok játszani. Például: <i>„3x Advanced Electrical Components összesen 45 Seedsért, ma este 21:00-kor”</i>. Egy egyértelmű chat a legtöbb vitát már az elején megelőzi.</li>
<li><b>Nézd meg a másik játékos értékeléseit.</b> Ha van pár negatív értékelése, vagy vadonatúj fiók egyetlen üzlet nélkül, legyél különösen óvatos, vagy kérd, hogy ő kezdjen.</li>
<li><b>Mindketten nyomjátok meg a Lock In gombot.</b> Csak akkor zárd le, ha minden részletben megegyeztetek.</li>
<li><b>Azt az Embark ID-t használd, amit a MetaForge mutat.</b> Miután mindkét fél lezárt, mindketten látjátok a másik Embark ID-ját. Pontosan ezzel az ID-val jelöljétek be egymást a játékban.</li>
<li><b>Találkozzatok, és adjátok át a tárgyakat</b> (lásd a következő részt).</li>
<li><b>Jelöld késznek az üzletet, és írj értékelést.</b> Az értékelések tartják tisztességesen a piacot, ezért ezt a lépést ne hagyd ki, se jó, se rossz üzletnél.</li>
</ol>

<h2 id="handoff">Az átadás raid közben</h2>
<p>A tárgyak egy raiden belül cserélnek gazdát, vagyis az ARC és más csapatok egy teljesen becsületes üzletet is tönkretehetnek. Egy kis tervezés sokat segít:</p>
<ul>
<li><b>A MetaForge-on kapott Embark ID-val álljatok össze egy csapatba</b>, és ellenőrizz minden karaktert. A hasonlító nevek régi trükkök.</li>
<li><b>Válasszatok csendes pályát és helyet.</b> Rögtön a spawn után cseréljetek, mielőtt megjelenik az ARC vagy más játékosok.</li>
<li><b>Beszéljétek meg, ki dob előbb.</b> Általában az kezd, aki az olcsóbb részt adja. Nagy üzletnél osszátok körökre: fele most, a többi utána.</li>
<li><b>A kisebb értékeket azonnal tedd a safe pocketbe</b>, ha van hely, hogy egy rossz harc ne vigye el az egész üzletet.</li>
<li><b>Addig nincs vége, amíg ki nem jutottatok (extract).</b> Maradjatok együtt, és csapatként menjetek ki.</li>
<li><b>Ha tudod, vedd fel</b> (Steam felvétel, ShadowPlay vagy OBS). Ha valami félremegy, egy videóval az értékelésed sokkal hasznosabb lesz másoknak.</li>
</ul>
<div class="tip"><b>Tipp:</b> Beszéljetek meg a chatben egy B tervet is, például: „ha meghalunk, 21:30-kor újrapróbáljuk ugyanezen a pályán”. Sok kínos üzenetet megspórol később.</div>

<h2 id="scams">Gyakori átverések és hogyan kerüld el őket</h2>
<table>
<tr><th>Amit mondanak vagy csinálnak</th><th>Mit tegyél</th></tr>
<tr><td>„Hagyjuk a MetaForge-ot, jelölj be és kész.”</td><td>Mondj nemet. Egyeztetés és lock-in nélkül nincs nyoma az üzletnek, és értékelés sincs.</td></tr>
<tr><td>Valaki olyan Embark ID-val csatlakozik, ami majdnem stimmel.</td><td>Csak abban a pontos ID-ban bízz, amit a MetaForge a lock-in után mutatott.</td></tr>
<tr><td>„Te dobj előbb” egy drága tárgynál, aztán lelép.</td><td>A nagy üzleteket oszd körökre, és nézd meg az értékeléseket. Ha nem hajlandó félúton találkozni, állj tovább.</td></tr>
<tr><td>Az átadásnál módosítja az üzletet („2 volt, nem 3”).</td><td>Mutass a chatre. Ha nem tartja magát hozzá, lépj vissza.</td></tr>
<tr><td>Egy ritka blueprint jóval a szokásos ára alatt.</td><td>Gyakran az egész stack ára, elírás vagy csali, hogy beszélgetést kezdj. Olvasd el a leírást, és vesd össze a mediánnal (lásd: <a href="../arc-raiders-blueprint-value/">mennyit ér egy blueprint</a>).</td></tr>
<tr><td>Valódi pénzes ajánlatok: PayPal, ajándékkártya, „boostolás”.</td><td>Ne. Sérti az Embark szabályait, és ez a klasszikus átverés.</td></tr>
<tr><td>Bárki, aki a MetaForge, Steam vagy Embark belépési adataidat kéri.</td><td>Soha ne add meg, semmilyen okból.</td></tr>
</table>
<div class="warn">Ha mégis átvernek, írj egy őszinte értékelést a részletekkel a MetaForge-on, hogy a következő játékos lássa.</div>

<h2 id="checklist">Ellenőrzőlista minden üzlet előtt</h2>
<ul class="check">
<li>Megnéztem a mediánárat az elmúlt pár napra, nem csak a legolcsóbb hirdetést.</li>
<li>Elolvastam a mennyiséget és a leírást (darabár vagy az egész stack ára?).</li>
<li>Megnéztem a másik játékos értékeléseit.</li>
<li>A tárgy, a mennyiség, az ár és az időpont le van egyeztetve a MetaForge chatben.</li>
<li>Mindketten lezártunk (Lock In), és az Embark ID pontosan egyezik.</li>
<li>Választottunk egy csendes helyet, és megbeszéltük, ki dob előbb.</li>
<li>A kijutás után késznek jelöltem az üzletet, és írtam értékelést.</li>
</ul>

<h2 id="faq">Gyors válaszok</h2>
<details><summary>Lehet közvetlenül kereskedni az ARC Raidersben?</summary><p>A játékban nincs kereskedési menü vagy aukciósház. A játékosok egy kereskedő oldalon, például a MetaForge-on egyeznek meg, aztán egy raidben ledobják egymásnak a tárgyakat.</p></details>
<details><summary>Ki dobja le előbb a tárgyakat?</summary><p>Általában az, aki az olcsóbb részt adja. Drága üzleteknél osszátok körökre az átadást, hogy egyik fél se kockáztasson mindent egyszerre.</p></details>
<details><summary>Mi a leggyakoribb átverés az ARC Raiders kereskedésben?</summary><p>Amikor valaki azt kéri, hagyjátok ki a piacot, aztán elviszi a tárgyakat és lelép. Ha az üzlet a MetaForge-on marad lock-innel és értékelésekkel, az megvéd.</p></details>
'''

ARTICLES["arc-raiders-blueprint-value/"] = '''<h1>Mennyit ér egy blueprint ARC Raidersben?</h1>
{meta}
<p class="lede">A legtöbb játékos számára a blueprintek a legdrágább dolgok, amikkel kereskedik, és az áruk nagyon ingadozik. Nincs egyetlen helyes ára egy blueprintnek, de van egy megbízható módszer, amivel kiszámolhatsz egy tisztességes árat. Íme.</p>
<nav class="toc"><b>Ezen az oldalon</b><ol>
<li><a href="#why">Miért mozog ennyire a blueprintek ára</a></li>
<li><a href="#method">Egy blueprint beárazása öt ellenőrzésben</a></li>
<li><a href="#mistakes">Hirdetések, amik megtévesztik az embereket</a></li>
<li><a href="#sell">Egy fölösleges blueprint eladása</a></li>
</ol></nav>

<h2 id="why">Miért mozog ennyire a blueprintek ára</h2>
<p>A blueprint egy craftolási receptet old fel. Egy raidben találod meg, kijutsz vele, aztán a <b>Learn and Consume</b> paranccsal véglegesen megtanulod a receptet. Az utolsó szó a lényeg: <b>minden megtanult blueprint eltűnik a játékból</b>. Utánpótlás csak új dropokból jön, a kereslet viszont folyamatos mindenkitől, aki még nem találta meg.</p>
<p>Ráadásul:</p>
<ul>
<li><b>A patchek és balanszváltozások</b> egyik napról a másikra népszerűvé tehetnek egy fegyvert vagy eszközt, és a blueprintje ára követi.</li>
<li><b>A haladás nullázása</b> (amikor a játékosok új Expeditiont kezdenek) sok embert visszaküld ugyanazoknak a blueprinteknek a vadászatára, így megugrik a kereslet.</li>
<li><b>A ritka blueprintek ritkán cserélnek gazdát.</b> Ha egy tárgy hetente csak néhányszor kel el, egyetlen hirdetés is úgy tűnhet, mintha az lenne „az ár”, pedig nem az.</li>
</ul>

<h2 id="method">Egy blueprint beárazása öt ellenőrzésben</h2>
<h3>1. A mediánt nézd, ne a legolcsóbb hirdetést</h3>
<p>A legolcsóbb hirdetés gyakran tévedés, troll vagy csali. A középmezőny (a medián) sokkal többet elárul arról, mennyit fizetnek valójában az emberek.</p>
<h3>2. Az elmúlt pár napot nézd, ne csak a mait</h3>
<p>Vesd össze az árat az elmúlt egy napban és az elmúlt öt napban. Ha a mai hirdetések jóval az ötnapos medián felett vannak, lehet, hogy egy kiugrást látsz, ami vissza fog esni. Ha jóval alatta, előbb derítsd ki, miért, mielőtt veszel.</p>
<h3>3. Nézd meg, mennyire forog valójában</h3>
<p>Három hirdetésből számolt medián csak tipp. Ötvenből számolt már megbízható. Minél kevesebb üzlet áll egy ár mögött, annál nagyobb tered van alkudni, mindkét irányban.</p>
<h3>4. Nézd meg a vételi hirdetéseket is</h3>
<p>A MetaForge-on a játékosok azt is meghirdetik, mit szeretnének venni. Ha valaki már most többet ajánl a szokásos eladási árnál, az a valódi eladási árad.</p>
<h3>5. Olvasd el az egész hirdetést</h3>
<p>Seeds, tárgycsere, vagy Seeds plusz tárgyak? Darabár, vagy az egész stacké? Két hirdetés ugyanazzal a számmal nagyon különböző üzlet lehet.</p>
<div class="tip"><b>Ökölszabály:</b> ha egy blueprintet több mint egyharmaddal az ötnapos mediánja alatt hirdetnek, akkor vagy nagyon jó üzlet, vagy valami nem stimmel. Mielőtt lecsapsz rá, olvasd el a leírást, és nézd meg az eladó értékeléseit.</div>

<h2 id="mistakes">Hirdetések, amik megtévesztik az embereket</h2>
<ul>
<li><b>Az egész stack ára.</b> Valaki a stack teljes árát írja be egy darab áraként. Ettől attól függően, melyik oldalon állsz, abszurdan olcsónak vagy abszurdan drágának tűnik.</li>
<li><b>Helyőrző árak.</b> Az 1 vagy a 999999 jelentése „tegyél ajánlatot” vagy „bármennyi”, nem valódi ár.</li>
<li><b>Régi hirdetések.</b> Egy napokkal ezelőtti hirdetés gazdája lehet, hogy már nincs online. A zöld „online” jelzés számít, ha még ma este kereskednél.</li>
<li><b>Seedsben beárazott tárgycserék.</b> A „blueprintet ezért a három tárgyért” csak akkor jó üzlet, ha az a három tárgy kevesebbet ér neked, mint a blueprint. Előbb mindegyiket árazd be.</li>
</ul>

<h2 id="sell">Egy fölösleges blueprint eladása</h2>
<p>Találtál egy duplikátumot, vagy egy blueprintet, amit már megtanultál? Lehet, hogy többet ér, mint bármi más a stashedben.</p>
<ul>
<li><b>Ha gyorsan el kell adnod:</b> hirdesd meg kicsivel a jelenlegi legolcsóbb ajánlat alatt.</li>
<li><b>Ha ráérsz:</b> hirdesd meg kicsit a medián felett, és várd meg a megfelelő vevőt. A ritka blueprinteknél kifizetődik a türelem.</li>
<li><b>Akkor hirdess, amikor a játékosok online vannak:</b> esténként és hétvégén. A hajnali 4-kor feltett hirdetés elsüllyed, mielőtt bárki látná.</li>
<li>Ha megvan a megállapodás, kövesd a <a href="../how-to-trade-safely-in-arc-raiders/">biztonságos kereskedés lépéseit</a>. A csalók pont a blueprintekre utaznak.</li>
</ul>
<figure><img src="{R}img/features/trends.jpg" alt="Egy ARC Raiders tárgy ártörténeti grafikonja az ArcTraderben, az eladási és vételi árakkal az idő függvényében" loading="lazy" width="1280" height="800"><figcaption>Ártörténet az ArcTraderben: egy tárgy eladási és vételi ára az idő függvényében.</figcaption></figure>

<h2 id="faq">Gyors válaszok</h2>
<details><summary>Elfogy a blueprint, ha megtanulod?</summary><p>Igen. A megtanulás véglegesen feloldja a receptet, és elhasználja a blueprint tárgyat. Ez az egyik oka annak, hogy a jó blueprintek drágák maradnak.</p></details>
<details><summary>Milyen pénznemért kereskednek blueprintekkel?</summary><p>A MetaForge-on a legtöbb ár Seedsben van. Néhány hirdetés inkább más tárgyakat kér, vagy Seedset plusz tárgyakat.</p></details>
<details><summary>Miért hirdetik ugyanazt a blueprintet nagyon különböző árakon?</summary><p>A ritka tárgyak ritkán cserélnek gazdát, az emberek elírják az egész stack árát, és egyes hirdetések csalik. A legjobb támpont a pár napos medián.</p></details>
'''

CTA = '''<aside class="cta">
<h2>Bízd az ellenőrzést az ArcTraderre</h2>
<p>Az ArcTrader ingyenes böngészőbővítmény a MetaForge piachoz. Minden hirdetést összevet a tárgy szokásos árával, megjelöli a kamu és az egész stackre szóló árakat, ártörténetet mutat, és szól, amikor egy keresett tárgyat valaki olcsón meghirdet.</p>
<div class="row"><a class="btn btn-gold" href="{chrome}" data-goatcounter-click="add-to-chrome-guide-hu-{gc}" data-goatcounter-title="Add to Chrome (HU guide {gc})"><img src="{R}img/chrome.svg" alt="" width="22" height="22">ArcTrader Chrome-hoz</a><a class="btn btn-ghost" href="{H}">Összes funkció</a></div>
<small>Ingyenes, nincs reklám, nincs követés. Az ingyenes MetaForge-fiókoddal működik. Nem hivatalos rajongói eszköz.</small>
</aside>'''

TITLES = {p["slug"]: p["og"] for p in PAGES}


def build(page):
    slug = page["slug"]
    en_path = os.path.join(ROOT, "guides", slug, "index.html")
    en = open(en_path, encoding="utf-8").read()
    depth = 2 if slug == "" else 3          # hu/guides/ or hu/guides/<slug>/
    R = "../" * depth                        # site root (images, css, scripts)
    H = "../" * (depth - 1)                  # Hungarian home page (/hu/)
    G = "" if slug == "" else "../"          # Hungarian guides hub
    en_url = SITE + "guides/" + slug
    hu_url = SITE + "hu/guides/" + slug
    gc = slug.strip("/") or "hub"

    # Search-engine data: copy the English one and switch it to Hungarian.
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', en, re.S).group(1))
    for x in ld:
        if x["@type"] in ("Article", "CollectionPage"):
            x["headline"] = page["og"]
            x["description"] = page["desc"]
            x["url"] = hu_url
            x["inLanguage"] = "hu"
        if x["@type"] == "BreadcrumbList":
            items = [("ArcTrader", SITE + "hu/"), ("Útmutatók", SITE + "hu/guides/")]
            if slug:
                items.append((page["crumb"], hu_url))
            x["itemListElement"] = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]
    faqs = re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", ARTICLES[slug])
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "hu", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]})

    if slug:
        crumbs = f'<div class="crumbs"><a href="{H}">ArcTrader</a> &rsaquo; <a href="{G}">Útmutatók</a> &rsaquo; {page["crumb"]}</div>'
        others = [p for p in PAGES if p["slug"] and p["slug"] != slug]
        related = '<section class="related"><h2>További útmutatók</h2><ul>' + "".join(
            f'<li><a href="../{p["slug"]}">{p["og"]}</a></li>' for p in others) + "</ul></section>\n"
        gu = "guides/"
    else:
        crumbs = f'<div class="crumbs"><a href="{H}">ArcTrader</a> &rsaquo; Útmutatók</div>'
        related = ""
    article = ARTICLES[slug].replace("{meta}", META.format(en=R + "guides/" + slug)).replace("{R}", R)
    on = ' class="on"' if slug == "" else ""

    html = f'''<!DOCTYPE html>
<!-- GENERATED by _tools/build-hu-guides.py. Do not edit by hand: change the script and run it again. -->
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page["title"]}</title>
<meta name="description" content="{page["desc"]}">
<link rel="canonical" href="{hu_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="hu" href="{hu_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<link rel="icon" href="{R}img/icon-128.png">
<link rel="stylesheet" href="{R}guides/guide.css">
<meta property="og:type" content="article">
<meta property="og:locale" content="hu_HU">
<meta property="og:site_name" content="ArcTrader">
<meta property="og:title" content="{page["og"]}">
<meta property="og:description" content="{page["desc"]}">
<meta property="og:url" content="{hu_url}">
<meta property="og:image" content="https://arctrader.app/img/og-image-v2.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<nav class="top"><div class="in">
  <a class="brand" href="{H}"><img src="{R}img/icon-128.png" alt="" width="26" height="26"><span>Arc<b>Trader</b></span></a>
  <div class="links"><a href="{H}#features">Funkciók</a><a href="{H}#video">Videó</a><a href="{H}#start">Kezdés</a><a href="{H}#faq">GYIK</a><a{on} href="{H}guides/">Útmutatók</a></div>
  <a class="pill pill-coffee" href="https://www.donably.com/superbe" data-goatcounter-click="donate-nav-guides" data-goatcounter-title="Buy me a coffee (guides nav)">&#9749;<span class="nav-coffee-t"> Hívj meg egy kávéra</span></a>
  <a class="pill pill-gold nav-get" id="nav-get" href="{CHROME}" data-start="{H}#start" data-goatcounter-click="add-to-chrome-nav-guide-hu-{gc}" data-goatcounter-title="Add to Chrome (HU guide nav)"><img src="{R}img/chrome.svg" alt="" width="18" height="18"><span class="nav-get-t"><span class="hu-long">Hozzáadás a Chrome-hoz</span><span class="hu-short">Telepítés</span></span></a>
  <details class="lang"><summary aria-label="Nyelv: magyar"><span class="fl fl-hu"></span><span class="lc">HU</span><svg class="car" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5L5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></summary><div class="lmenu"><a href="{R}guides/{slug}" hreflang="en" lang="en" data-goatcounter-click="lang-en-guides" data-goatcounter-title="Switch to English (guides)"><span class="fl fl-gb"></span>English</a><a href="./" hreflang="hu" lang="hu" aria-current="page"><span class="fl fl-hu"></span>Magyar</a></div></details>
</div></nav>
<main>
{crumbs}
<article>
{article}</article>
{CTA.format(chrome=CHROME, gc=gc, R=R, H=H)}
{related}</main>
<footer>Az ArcTrader nem hivatalos rajongói eszköz, nem a MetaForge vagy az Embark Studios készítette, és nem is áll kapcsolatban velük. Piaci adatok: <a href="https://metaforge.app/arc-raiders">MetaForge</a>. Az ARC Raiders és a hozzá kapcsolódó nevek és képek a jogtulajdonosaik védjegyei. &middot; <a href="{R}privacy-policy.html">Adatvédelem (angol)</a> &middot; Kapcsolat: raidertraiders@gmail.com</footer>
<script src="{R}guides/store-button.js"></script>
<script src="{R}analytics.js" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, "hu", "guides", slug, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("Wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    for p in PAGES:
        build(p)
