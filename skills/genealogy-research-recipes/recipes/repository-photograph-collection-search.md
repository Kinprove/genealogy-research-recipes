---
id: "repository-photograph-collection-search"
title: "Search repository photograph collections by place and subject"
summary: "Search repository photograph collections for an ancestor, home, shop or community by place and subject."
kind: "records"
scope: {"platforms": [], "tasks": ["Search current and completed auction or marketplace lots for old family photographs."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "REPOSITORY-PHOTOGRAPH-COLLECTION-SEARCH-01", "text": "Do not compare faces yourself and do not name anyone from appearance. Resemblance is never evidence on its own: a recognition stays an attributed claim until documents support it."}]
handoff: ["family-photograph-attribution-and-dating", "soviet-personal-file-recovery", "usa-immigration-search-recovery"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["publish", "third-party-tool", "request", "upload"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Family papers, photographs, oral history and heraldry", "order": 4130}
---

# Search repository photograph collections by place and subject

Use this recipe when you need an image of an ancestor, or of their home, shop or community. It covers holdings from photographers, studios, historical societies and manuscript collections. The common mistake is to search the photo database for the ancestor's name, get no hit and report that no image exists. A related mistake is to treat a donor caption, a geotag the holder added, or a facial resemblance as a settled identification or an exact location.

This recipe covers search coverage and caption provenance. For a located Swedish aerial view, it also names the next resident and ownership records to search.

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting a photo into an AI tool sends images of people who may be living, and the photo holder's data, to a third party; answer the privacy gate in `SKILL.md` first.
- For AI analysis of context clues in a photo, such as a car model, a uniform or a shop sign, use [AI for documentary records § What to delegate freely](ai-for-documentary-records.md), which treats such output as leads. Faces are never compared.
- Identity rulings belong in [evidence/proof judgment](evidence-proof-judgment.md).
- Record your searches with the [research log](research-documentation.md).
- For street and business names by year, use [city-directory observations](city-directory-observation-workflow.md).

## Contents

- Find the collections that cover the town and period
- Browse by place, subject and business, not by person
- Search Historypin by place and collection
- Riddarhuset portraits: select the branch, then inspect the object
- Browse neighboring aerial-image series and paper copies
- Exhaust each repository's surfaces before reporting no image
- Check records that carry a portrait
- Add family-uploaded memorial portals in former Soviet cases
- Search auction and marketplace lots
- Keep each statement about the image separate
- Record a proposed identification as an attribution
- Return

## Find the collections that cover the town and period

Start from the family's locality and date range, not from the name. List these candidate holdings:

- **Local studio negatives.** Browse school, church and group portraits under the town and studio. In 2016 James Tanner described St. Johns, Arizona, glass negatives being added to FamilySearch Memories, including class groups [S1]. Search images filed under the school or class even if an individual pupil is unnamed.

- **Record the institution’s access instructions with the call number.** The University of Arizona’s Overson family photograph collection, MS 549, dates from 1840 to the 1950s, chiefly the 1920s–1940s. Its collection page illustrates a circa-1916 graduation group (box 1, folder 1), says the images were scanned and directs researchers to visit for access. A negative and a print can yield separate scans of the same exposure [S43 @2026-11-19]. The Utah Historical Society lists the Larson Studio Negative Collection, 1916–1968, as Mss C 230 [S44 @2026-11-19]. Log the items actually examined in each collection.

- **Historical-society photo databases.** Find them through the society's website or social-media page [S5].
- **Follow a county society’s links to the holding repository.** In Surry County, North Carolina, the society’s website led Lisa Lisson to a local digital collection containing a family portrait [S4]. Record the repository and item citation as well as how you found it.
- **Unidentified-photo collections.** Search named portraits by surname. For unnamed items, use the photographer’s town and state. The DeadFred account describes this route through its “Mysteries” category [S7].

**Local public library photograph collections.** Browse the library’s local-history photo collection directly and log it separately from a search of the general catalogue [S42]. According to Melina Papadopoulos’s guide, a library photo collection is a place to look for period views of a school, church, business or landmark connected to the ancestor [S41†].

Check the town library’s local-history or research links for a library-managed Flickr photostream [S70]. If it lists a relevant album, browse it and log it as a separate photo collection [S72].

**Topothek community archives.** For historical photographs and heirlooms from private collections, follow the Topothek lead in CompGen’s ICARUS coverage [S253 @2026-12-12] [S254 @2026-12-12]. Open the locality’s archive from the [Topothek directory](https://www.topothek.at/en/our-topotheques/) [S255 @2026-12-12]. Browse the local subject lists and narrow the dates [S256 @2026-12-12]. For heirlooms, include object entries alongside image entries where both categories appear [S256 @2026-12-12] [S257 @2026-12-12]. Limit a miss to the local archive, categories and dates examined.

**Mourning and memorial images.** Use specialist collections for examples of memorial formats [S77 @2026-11-22]. Browse the Burns Archive’s Death & Memorial examples [S78 @2026-11-22]. Use the Thanatos Archive when the user already has subscriber access [S104 @2026-11-22]. Record a missed search against the specific material examined.

**Langhans studio portraits.** Search the surviving studio photographs in the Langhans online archive [S79 @2026-11-22]. Use the sitter’s historical name in the filter or browse the relevant category [S81 @2026-11-22]. Limit a miss to the searched part of the recovered Galerie osobností and continue to other holders for the sitter [S80 @2026-11-22].

**Moroccan Jewish community photographs.** According to the transcript excerpt, Raquel Levy-Toledano points to a Brussels collection [S220† @2026-12-12]. Open the Centre de la Culture Judéo-Marocaine’s [Photothèque](https://www.judaisme-marocain.org/phototheque) [S221 @2026-12-12] [S222 @2026-12-12]. Use the historical town under **Origine** and the subject under **Thème**, as in the Fès synagogue record [S223 @2026-12-12]. For related historical documents, check the Centre’s [Bibliothèque](https://www.judaisme-marocain.org/bibliotheque) under **Sujet**, including *Actes et documents* [S224 @2026-12-12] [S225 @2026-12-12]. Log the two catalogues separately.

**Åbo Akademi naval portraits.** For a historical portrait credited to Åbo Akademis bildsamlingar, search [Åbo Akademi’s archive catalogue in Finna](https://abo.finna.fi/arkiven/) [S126 @2026-12-11] [S127 @2026-12-11]. When the published credit gives a Swedish rank, initials and surname [S125 @2026-12-11], search with those terms before trying an expanded name.

**Gustaf Retzius’s 1873 expedition portraits.** For early portraits from Karelia or Häme, follow the collection lead from Kaisa Kyläkoski [S108 @2026-12-12]. Open **Gustaf Retziuksen kuvat Finnassa** from [Museovirasto’s acquisition notice](https://www.museovirasto.fi/fi/ajankohtaista/gustaf-retziuksen-suomessa-1873-tekemien-tutkimusten-kuva-aineistoa-on-hankittu-museoviraston-kokoelmiin-ruotsista) [S109 @2026-12-12]. If the link fails, search [Museovirasto’s Finna catalogue](https://museovirasto.finna.fi/) for images by `Retzius, Gustaf` [S204 @2026-12-12] [S205 @2026-12-12]. Check each candidate’s caption and locality, and limit a miss to the images searched.

**Jens Andreas Friis’s 1867 photographs.** For places in Finland on Friis’s route, include his portfolio at the National Library of Norway [S238 @2026-12-12]. Use the library’s [image search](https://www.nb.no/samlingen/bilder/) for `Jens Andreas Friis` and the locality [S239 @2026-12-12]. If the municipality name misses, try the named stop and the historical subject wording, such as `Ukkola` and `Skydsstation` in Kaisa Kyläkoski’s item reference [S237 @2026-12-12]. Check the inscription on the mounted print for the place and subject. Record both the sheet and photograph numbers when shown [S238 @2026-12-12].

**Artur Faltin’s glass negatives.** For early twentieth-century Helsinki views from Faltin’s glass negatives [S211 @2026-12-12] [S213 @2026-12-12], use the photographer search described by Kaisa Kyläkoski [S210 @2026-12-12]. In [Museovirasto’s Finna catalogue](https://museovirasto.finna.fi/) [S205 @2026-12-12], enter `Faltin, Artur` in **Author** and select **Available online** [S212 @2026-12-12]. Check the date and medium on each candidate. Limit a miss to the filtered results.

**Estonian National Archives photographs.** For the historical photographs that Günter Junkers’s guide sends to FOTIS [S198 @2026-12-12], open Meediateek from the archive’s [Estonian-language photo guide](https://www.ra.ee/film-foto-heli/foto/) [S199 @2026-12-12] [S200 @2026-12-12]. Search by historical place or subject across fonds before narrowing to one collection [S199 @2026-12-12].

Use only collections whose catalogue or description actually covers the place and period. Do not assume that a photographer's work survives for the family's town.

**U.S. buildings in the Carol M. Highsmith Archive.** For a place view, use the collection highlighted by Judy G. Russell, according to her post excerpt [S161† @2026-12-11]. Search within the Library of Congress’s [Highsmith Archive](https://www.loc.gov/pictures/collection/highsm/) by locality and by building name or type for views from 1980 onward [S162 @2026-12-11] [S163 @2026-12-11]. If the photograph postdates the family event, label it as a later view of the place.

**Clark Family Photography Collection.** For historical views of everyday life in Appalachia, use the University of North Texas collection that Roberta Estes searched [S218 @2026-12-12]. In the [Clark Family Photography Collection](https://digital.library.unt.edu/explore/collections/CFPC/), browse **Counties** for the historical locality, such as Claiborne County, Tennessee. After a county miss, clear the county filter and browse *Tennessee Select* under **Titles** [S219 @2026-12-12]. Limit a miss to the digital selection you searched.

**Historical California views.** Search the California Historical Society holdings by town, neighborhood or mission name. According to Nancy Hendrickson’s guide, the USC digital series is titled *California Historical Society Collection, 1860–1960* [S55† @2026-11-20]. Search Stanford’s SearchWorks and Archival Collections for the transferred holdings, and check the collection page for digitization updates [S56 @2026-11-20] [S58 @2026-11-20]. Record the item’s date and medium so a mission drawing stays distinct from a photograph. Log a catalogue description without an image as a lead.

For a town, church or school in Russia, add History of Russia in Photographs (russiainphoto.ru). On 2026-11-12 its About page described 214,551 photographs taken on the territory of Russia from 1840 to 1999; 174,880 were placed by museums, archives and private owners and 39,671 uploaded by site visitors. It can be searched by the place where the print or negative is kept, and photos with a recorded location appear on a map [S33 @2026-11-12]. Vera Miller suggests starting with a surname or a town or village name translated into Russian, and reports portraits, class graduations, churches and street views among its photos [S34 @2026-11-12]. Use a hit as a place or context image. Record the holder and caption as the holder's claim, keep visitor uploads apart from museum and archive items, and never identify a person in it by appearance.

**William Carrick’s Tula portraits.** For reference photographs of women’s dress in Tula Governorate, start with the Kunstkamera’s Carrick collection 160 [S139 @2026-12-11]. Search for «Крестьянка Тульской губернии», the title reported in the Dzen excerpt [S138† @2026-12-11]. Darya Chukalina’s reproduction cites Kunstkamera object 32330 [S140 @2026-12-11]. Treat the dress as local context.

**Shabelskaya costume photographs.** For Tula Governorate, use the collectors’ names Сидамон-Эристова and Шабельская to search the State Historical Museum’s photographs of headwear and women’s costumes, following the route reported in the Dzen excerpt [S138† @2026-12-11]. The museum uses both names in its series credit [S141 @2026-12-11]. Also check the Russian Ethnographic Museum’s photograph groups 13231 and 8764-761-843 for Tula captions [S142 @2026-12-11]. Use the caption’s governorate for each item.

PastVu (pastvu.com) collects users' images of human life and settlements up to the year 2000. Moderators select what is published, the uploader enters the year and the source, and comments serve to discuss the images [S38 @2026-11-16]. On its map, images are grouped into clusters that split into smaller clusters or single images as you zoom in; a time slider limits the markers to a range of years, and a thumbnail opens the full image with its information [S39 @2026-11-16].

For a PastVu place image, record the uploader’s locality, period and camera direction. Credit a later correction to its commenter and check it against a map or dated landmark before using it. Novozhilova’s 2021 Taganrog example shows why the upload and the comments need separate attributions [S40]. A matched view can illustrate the town without identifying a sitter.

Use Goskatalog, the Russian Museum Fund’s state catalogue, to find related objects at the same museum [S37]. Novozhilova’s 2020 account searched a surname, narrowed by museum or object type, and inspected each item’s description and holder [S35]. In 2025 a family researcher reported seeing a Raichikhinsk museum portrait captioned N. G. Oleshko with his wife Taisia Dmitrievna, followed by an employment book, military card and medals. She proposed a relative on the strength of the name and museum town. The captured post did not include the images [S36]. Check the family details in the documents against the caption. A museum’s town and a surname alone cannot identify the couple.

The Goskatalog portal was inaccessible from this check on 19 November 2026 (connection timed out) [S46† @2026-11-19]. Record an unsuccessful connection separately from a completed search returning no objects.

**Tula regional archive photographs.** According to the Dzen excerpt, the author suggests trying **Фотокаталог** for historical Tula photographs [S206† @2026-12-12]. Look for it in the main menu of the [State Archive of Tula Oblast portal](https://gato.tularegion.ru/), where the 2020 demonstration shows it as a separate entry [S207 @2026-12-12]. Log this catalogue separately from Goskatalog. If you cannot open the photo catalogue, log it as unsearched.

**Tula Arms Factory staff photographs.** According to the Dzen excerpt, the author points to photographs of factory staff taken in 1912 [S250† @2026-12-12]. Start with `ГАТО, ф. Р-3097 Ф, оп. 3` [S251 @2026-12-12]. Browse by department or workshop, as in the assembly-shop group published by *Tulskaya Molva* [S252 @2026-12-12]. Check the captions and any inscriptions for surnames. The published caption for administration portrait `д. 83в` names several staff members [S251 @2026-12-12]. Record each name as an attribution and limit a miss to the groups examined.

## Browse by place, subject and business, not by person

1. Limit the search to one relevant collection at a time. Search or browse by:
   - place and date
   - street and building
   - business name
   - group subject: classes, graduations, teams, events [S1], [S2], [S6]
2. Browse generic titles within the period of a known event. In the Larson Studio collection, Myntti reported finding his mother-in-law’s 1956 graduation portrait under “Unknown Woman” [S2]. His library account also records the family’s response and the later catalogue update [S45]. A later search under the sitter’s name can therefore retrieve an image indexed anonymously at the time of discovery.
3. Search the business and historical street name. The historical-society description named the hardware store but omitted the great-grandfather pictured inside it. His surname was part of the business name [S5]. Check period directories for name and address changes.
4. Query an ancestral town and state in the unidentified subset. A DeadFred search found a candidate through those two place fields even though the family surname was absent [S7]. Save the item and its caption for a separate attribution check.
5. Try the surname alone and limit the format to images [S3]. Repeat with spelling variants. Record the collection searched and the names actually returned.

**Dead Fred search fields.** Start with the few fields you can support [S73 @2026-11-22]. Use Detailed Search while signed out and try the maiden name, photo type or photographer’s state or province as separate searches [S74 @2026-11-22]. If you have only a studio imprint, browse Photographers by its first letter [S75 @2026-11-22]. Run a separate Mysteries search by county and state or province for images without a filed surname [S76 @2026-11-22]. Record the form and fields used for each result.

**Dead Fred searches for relatives.** After a surname miss, follow Roberta Estes’s suggestion to look for the ancestor’s children or siblings [S137 @2026-12-11]. Search the Last Name field for other documented surnames borne by their deceased children or siblings [S74 @2026-12-11]. Record any sitter name as the catalogue’s attribution.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Geneanet photo query sends the subject’s name and any commune, school or regiment details entered to Geneanet. Answer the privacy gate in `SKILL.md` before submitting details about anyone who may be living.

**Geneanet group photographs.** Search Geneanet for the ancestor’s name in the free collaborative [Photos anciennes collection](https://www.geneanet.org/photos-anciennes/) [S201 @2026-12-12] [S202 @2026-12-12]. After a name miss, browse the wedding, military and class themes [S202 @2026-12-12]. Under **Plus de critères**, try the commune alone, the school name or the regiment number [S203 @2026-12-12]. Record any sitter tag as the contributor’s attribution and require documentary support before identifying the sitter.

**Search for what the camera faced.** Search for neighboring buildings, landmarks, and the camera’s vantage point when a building is missing from address results [S84]. Enlarge the edges and backgrounds of candidate views. Compare a building’s position against at least one dated view from another angle and record visible numbers or landmarks as separate clues [S82]. The Helsinki City Museum’s Berga 7 title names the foreground property, so search its view as a candidate for buildings behind that property [S83].

**Fort Monroe postcards.** Take `Fortress Monroe` and `Old Point Comfort` from the Library of Congress title as separate catalogue terms. For the hotel, pair `Chamberlin Hotel` with `Old Point Comfort`, following the wording on a reproduced card of unknown date. Open candidate cards and compare the catalogue title, printed caption and depicted place. Record the card’s date separately from the building’s dates. [S265] [S266]

**Buildings named in demolition notices.** Search the address and named structure under their period forms, including former street names. Browse views from before and around the date of the notice, and label each by the phase it actually shows [S85]. When the notice says photographs were taken, save the building name and issue date as retrieval leads [S86]. A view catalogued as building work at Albertinkatu 23 gives the construction phase. Look to the notice and earlier views for the removed buildings [S87].

**Breslau and Lower Silesian building views.** Follow Günter Junkers’s suggestion to look for an ancestor’s home on old postcards [S190 @2026-12-12]. Browse the historical building photographs and postcards for Breslau (Wrocław) in Wratislaviae Amici’s [Polska na fotografii](https://polska-org.pl/) [S191 @2026-12-12]. For a home elsewhere in Lower Silesia, use the regional browse Junkers describes, then choose the town and the building [S190 @2026-12-12] [S192 @2026-12-12]. Limit a miss to the town and views examined.

**Southern synagogue postcards.** According to the *Family History Today* talk excerpt, the presenter points to the College of Charleston’s postcard collection and exhibit [S258† @2026-12-12]. In [*Synagogues of the South*](https://synagoguesofthesouth.charleston.edu/the-exhibition/), choose the state under **Locations** [S259 @2026-12-12] or browse **Architectural Styles**, using chapter date ranges where given [S260 @2026-12-12]. Open the building entry and check the postcard date separately. In Savannah’s Temple Mickve Israel entry, 1878 dates the building and the postcard is undated [S261 @2026-12-12]. After an exhibit miss, check the [William A. Rosenthall Judaica Collection – Postcards](https://lcdl.library.cofc.edu/content/william-a-rosenthall-judaica-collection-postcards/) separately in the Lowcountry Digital Library [S262 @2026-12-12].

**Helsinki street and aerial photographs.** Look for both kinds of view of a vanished building, following the example reported in Kaisa Kyläkoski’s blog [S117† @2026-12-11]. Use the [Helsinki City Museum’s Finna catalogue](https://hkm.finna.fi/?lng=en-gb) [S119 @2026-12-11] for photographs cited on Helsinkikuvia, which closed in December 2025 [S118 @2026-12-11]. Use the museum’s subject classification to choose search terms. Try the historical street address for an inner-city building and the district for a suburban site. Search by district for aerial photographs even when you already have a street view [S120 @2026-12-11].

**Helsinki properties with numbered names.** Search with the historical property name and number together, as in Kaisa Kyläkoski’s Töölö captions [S234]. Run this query separately from the street-address search. Match the full designation in the item caption and check the exposure date [S83].

**Later views of the Saimaa Canal locks.** For a second view of a lock, follow Kaisa Kyläkoski’s lead to Prokudin-Gorskii [S226] [S227]. Open the [color reproduction on Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Prokudin-Gorskii-199.jpg) of Library of Congress image `prokc.20199` [S228]. Keep the later exposure separate from the travel-book plate, and match the lock structures before assigning both views to the same site.

**Finna street-name misses.** Retry a building search by business name or district. Inspect candidate images for an inscribed street name and try that wording in a separate search, following the clue Kaisa Kyläkoski reports [S210 @2026-12-12]. Check the place field on each record. For Faltin’s [1921 cable factory view](https://www.finna.fi/Record/museovirasto.53673625-abf4-4383-a4af-23fadbb46c1b) (`HK8304:20.8`), *Paikka aiheena* (Place as subject) lists Punavuori, Telakkakatu and Merimiehenkatu [S213 @2026-12-12].

**Recover a Helsinkikuvia item by ID.** When an old item link fails, take the full `image_id` value from it [S121 @2026-12-11] and try it after `https://www.finna.fi/Record/` [S122 @2026-12-11]. Check the photographer and subject on the returned record and save its catalogue URL. If the ID yields no record, search Finna by photographer and subject.

**Occupants in Helsinki photo descriptions.** Open the item record for a historical Helsinki address hit and read past its title to *sisällön kuvaus* (content description) for earlier occupants’ names, roles and dates [S129 @2026-12-11]. Use the names and roles as occupancy leads, following the clue reported in Kaisa Kyläkoski’s post excerpt [S128† @2026-12-11]. Keep the occupancy dates separate from the exposure date.

**Photographs of the 1876 Finnish collecting expeditions.** For the Western Finnish expedition, start with Säkylä and Köyliö, the collecting area announced in the 15 March 1876 *Uusi Suometar* notice reproduced by Kyläkoski [S146 @2026-12-11]. Open [Museovirasto’s HK19110320:1 record](https://finna.fi/Record/museovirasto.875E9B5F63D325434B410510613DD76E) and record the seated and standing positions from its content description as the museum’s attributions [S147 @2026-12-11]. Check the names against the expedition roster [S148 @2026-12-11]. Keep the notice’s planned collecting area and the catalogue’s subject place (Säkylä) and place of manufacture (Turku) separate.

**Julia Widgrén’s 1876 photographs.** For the Ostrobothnian expedition, follow Kyläkoski’s suggestion to look for Widgrén’s 1876 photographs of rural people in Finna [S146 @2026-12-11]. Search by photographer and year, then use the documented stops at Vöyri (Vörå) and Alahärmä to narrow the search [S148 @2026-12-11]. Use [Museovirasto’s KK144:1](https://museovirasto.finna.fi/Record/museovirasto.8FE7F9D795780762E9A2A3B723321D28), an Alahärmä interior credited to Widgrén, as a candidate [S149 @2026-12-11]. Keep catalogue hits as leads until documentation connects the individual photograph to the trip.

## Search Historypin by place and collection

Browse Historypin’s contributed photographs, videos and stories while signed out [S60 @2026-11-21] [S61 @2026-11-21]. In the [Pins map](https://www.historypin.org/pins/map), enter the town from a census or city directory in Search Location. Narrow with a historical neighborhood, street or public landmark and use the Image and Date Range filters for period views of schools, churches, workplaces or nearby streets [S61 @2026-11-21]. Use those views as local context. If the map is empty, log the area and filters and continue with other repositories. The map covers what contributors chose to pin [S60 @2026-11-21].

The presenter reported in July 2023 that starting with the city appeared to surface the intended street [S59† @2026-11-21]. Try that order for an ambiguous street name and verify the suggested locality in the user’s own account or signed-out view. If Search Location only resolves the city, try the historical street name under Keywords [S61 @2026-11-21].

If a town search is empty, zoom out and inspect pins just beyond its boundary. A search confined to Euclid, Ohio, would miss Euclid Beach Park in Cleveland, as shown by the search reported in the July 2023 interview [S59†] [S65].

Open a relevant pin from the map or results list. Read its description and any contributor notes, save its URL, and follow its Collections links to look for related images [S61 @2026-11-21] [S62 @2026-11-21] [S64 @2026-11-21].

Search [Collections](https://www.historypin.org/collections/) separately by locality or a keyword such as an event name [S63 @2026-11-21]. Open a matching collection and inspect its pins and map [S64 @2026-11-21]. Log each search surface separately.

## Riddarhuset portraits: select the branch, then inspect the object

Use this branch for a portrait sought through a Swedish noble family. A surname can
return several distinct families or branches. ArkivDigital's October 2026 Minerva
demonstration distinguishes family searching from object searching, then demonstrates
a separate ArkivDigital portrait index leading to cards, images and identifying backs
[S14]. These are complementary search surfaces, not a demonstrated complete crosswalk
between the two services.

1. Start with independently supported family context. In Minerva's family results,
   preserve the full name, noble rank, introduced number and branch qualifier actually
   supplied. Keep same-surname entries separate until the target branch is resolved;
   an attractive portrait does not resolve that choice.
2. Search the selected family page's related objects and the separate object search.
   Record the family/branch filter and object type, such as portrait or photograph,
   used on each surface. The demonstration also searches other objects; a document
   result and a portrait result are different targets. Do not assume every family
   has the same object coverage or that one result searches the other surface.
3. Check ArkivDigital's Riddarhuset portrait finding aid as a separate surface, using
   the supported family name. Save the returned locator and open it. In the
   demonstration, the first image is a catalogue card rather than the portrait [S14].
   Verify which object the current image shows before marking a portrait retrieved.
4. Browse the adjoining images for the matching portrait and any photographed reverse.
   Record each card, front and back with its own image locator and observed connection;
   do not assume a fixed image offset or that every object has a digitized reverse.
   Copy identifying inscriptions and cataloguer attributions separately, retaining
   their wording and any conflict. A reverse can supply a statement about the sitter;
   it does not establish that statement's correctness.
5. Compare the retrieved object's stated person, dates and branch with the search
   context, keeping uncertainty explicit. Do not identify a face or adopt a family
   relationship from a surname, a card or the presentation's example. Return missing
   objects, uninspected reverses and unresolved branch matches as those exact gaps.

Record Minerva and ArkivDigital searches separately, linking their results only when
the inspected descriptions or objects support the connection. In the 2026 talk,
Riddarhuset explicitly describes its genealogies as Word/PDF documents rather than a
database answering spouse, child or parent queries [S14]. A family hit therefore does
not execute such a relationship search. The talk establishes a historical retrieval
route, not current controls, complete holdings or a verified portrait identification.

## Browse neighboring aerial-image series and paper copies

**A series marker is not the photographed house's coordinate.** In its July 2026
demonstration, ArkivDigital explains that it positioned aerial series from routes
drawn on flight maps, without knowing the exact house locations or the path flown
between houses [S15]. Keep that series position separate from a house location
established from the actual view. Proximity to a marker does not geolocate the image.

**Inspect several surrounding series, not only the nearest map marker.** In ArkivDigital's June 2024 demonstration, the presenter says the precise flight routes are unknown and recommends opening several nearby series [S11]. The nearest marker is a starting point; it does not establish which views the flight contains.

**Check for a corresponding paper-print series as well as the negatives.** Establish the relationship from the collection's actual metadata and images. ArkivDigital's June 2026 demonstration shows negative series marked O and paper-copy series marked R; some scanned print backs supply a place or purchaser's name [S12]. Follow that counterpart route where it exists, rather than assuming every negative has a surviving print.

Use [archival image coverage verification](archival-image-coverage-verification.md) to check the observed order and sides. In the 2026 demonstration, stepping two images at a time could show only fronts or only backs [S12]. Do not count a run of fronts as inspection of both sides. Record the series/item locator and the side that supplies a clue. The examples describe those historical demonstrations; check the actual collection and viewer before relying on their codes or controls.

**For a located Swedish aerial view, search residents by the period property designation.** ArkivDigital's April 2026 demonstration advises locating the view, using historical maps to recover its address or *fastighetsbeteckning* at that time, then searching the designation in *Sveriges befolkning 1940–1990* [S13]. Search it only for the ancestor's household, and note only the names and family positions the question needs; do not record later or possibly living residents or use the register to find a living person. An approximate flight marker or a name on a print back is a clue; it does not establish that location.

**Keep the ownership search separate.** The same demonstration directs ownership questions to *fastighetsböcker* (property books), mentioning Riksarkivet's reading rooms [S13]. A population-register resident is not thereby the owner. Check the relevant historical property and ownership entry separately; the demonstration does not establish current holdings or access.

**Oscar Bladh aerial photographs.** The available excerpt of *100 000 Bildminnen* describes 58 aerial photographs taken by Bladh and a separate Aero Materiel AB group in which some images lack a named photographer. Use both groups as leads for the target locality and period. Check coverage in the item records and record each candidate’s exposure date and credit as given, including any company credit. The source description is based on the available excerpt. [S263]

For Gullbergsvass, use `Industriområdet Gullbergsvass 1935` and `Oscar Bladh` as retrieval terms from the published caption, which credits Regionarkivet för Västra Götalandsregionen och Göteborgs Stad. Match a candidate to the published view and verify its item reference, locality and exposure date. Check online availability and reuse rights for that item. Verify any building identification independently. [S264]

**Danish aerial photographs.** For a historical property, use Danmark set fra luften, the route recommended in Peter Olsen’s property-history guide according to the saved excerpt [S105† @2026-11-22]. Start with the property’s historical address and zoom out after an empty map search to widen the area searched. Use an image’s series ID to look for adjoining frames [S106 @2026-11-22]. Record the item ID, the address or parcel fields shown, and how the location was assigned. Treat a ledger name as a purchaser clue and verify the placed image against the historical property independently [S107 @2026-11-22].

**Czech aerial survey frames.** For a site altered by a reservoir, retrieve individual frames in the Czech Land Survey Office’s [Archiv](https://ags.cuzk.cz/archiv/). Select *Letecké měřické snímky* (aerial survey photographs). Mark the historical site on the map or draw an area covering the old and new sites, then open the thumbnails from before and after the change [S187 @2026-12-12]. For Červená nad Vltavou, start with the 1951 and 1961 views reported by Blanka Lednická [S186 @2026-12-12]. Record the exposure date and identifier from each frame’s details. Keep the frames distinct from orthophotos and leave distance measurements to a rectified source [S188 @2026-12-12].

## Exhaust each repository's surfaces before reporting no image

**Search across photographers, then record which collections returned hits.** In BYU’s 2016 demonstration, the George Edward Anderson collection supplied most results for a surname filtered to images, but other collections also returned photographs. Include C. R. Savage as well as Anderson when their coverage fits [S3].

**Then search the manuscript finding aids.** The same presenter notes that many photographs in BYU's manuscript collections had not been digitized and would not appear in the digital photo collections [S3]. Search the manuscript finding aids at every repository, not only at BYU.

**Deposited family albums.** For family albums deposited at a Russian municipal archive, open the public description of the personal fonds, following the route reported in the community post [S123†]. Check for a separate *опись фотоальбомов* (photograph album inventory) even after a miss in the photograph inventory [S124]. Record the fonds, inventory and album references as leads to the album pages.

**Baden deportation photographs.** For photographs of the October 1940 deportation of Jews from Baden to Gurs, open the separate *Quellenbeilage* on the Landesarchiv Baden-Württemberg’s *Archivnachrichten* 71/2025 download page [S113 @2026-12-11] [S114 @2026-12-11]. The full issue contains the same material under *Geschichte original*, pp. 54–62 [S115 @2026-12-11]. Use M5 (p. 56) to look up the departure town. For each reproduction you inspect, record its M number, the institution named in the *Vorlage* credit and any item reference. Treat additional photographs counted in M5 as retrieval leads [S116 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> YIVO catalogue registration sends the user’s account details entered on the form to the People of a Thousand Towns service. Check the fields shown and answer the privacy gate in `SKILL.md` before the user submits.

**Access to YIVO’s town catalogue.** According to the Center for Jewish History talk excerpt, the librarian suggests signing in before browsing town photographs [S232† @2026-12-12]. If the user needs access, follow the registration link under *People of 1,000 Towns* in the Center’s [YIVO Digital Assets guide](https://libguides.cjh.org/yivodigitalassets/OnlineResources) [S233 @2026-12-12] and have the user complete any required registration directly.

**YIVO town photographs.** According to the Center for Jewish History transcript excerpt, the librarian searched YIVO’s *People of a Thousand Towns* by town [S164†]. For prewar Jewish communities in Eastern Europe [S165], search by the historical town name and browse the results for portraits, events and place views [S166]. Mark an unavailable catalogue as unsearched.

**Beyond the YIVO town catalogue.** According to the Center for Jewish History transcript excerpt, the online town catalogue covers only part of YIVO’s photograph holdings [S164† @2026-12-11]. After a miss or an unavailable search, check YIVO’s [Territorial Photographic Collection (RG 120)](https://yivoarchives.yivo.org/?id=32569&p=collections/controlcard). Look up the country inventory and then the town where the inventory is arranged by place. Use the family-name card catalogue for the Russia II subdivision [S167 @2026-12-11]. Record any item or folder reference even when there is no image online.

**Galician town films.** Alongside the photograph search, check the Center for Jewish History’s *Galicia Resources* notes for Kolbuszowa (1929) and Sedziszow (1935), both listed under YIVO’s Film Collection (RG 105). Keep the 1929 lead open if a collection heading starts in the 1930s. Confirm the film reference and check the scene’s locality before recording a timecode. If playback is unavailable, log the film as an uninspected lead. [S267]

**Privacy gate:** <!-- privacy-gate: request --> A YIVO photograph request sends the user’s name and account contact details, the item reference and any sitter details included to Center for Jewish History staff. Use archival references in place of private family details. Answer the privacy gate in `SKILL.md` before submitting.

**YIVO reading-room access and copies.** For an identified photograph, have the user request the item for the Lillian Goldman Reading Room through the Center for Jewish History research account, subject to the collection’s access rules [S168 @2026-12-11]. For a digital copy of an eligible photograph, have the user submit a *Photoduplication Request* with the item reference or box and folder [S169 @2026-12-11].

**Postwar displaced-persons camp photographs.** According to the transcript excerpt, the presenter points to Yad Vashem for photographs of displaced-persons (DP) camps [S130† @2026-12-11]. Search [Yad Vashem’s Photo Archive](https://collections.yadvashem.org/en/photos) by camp name and subject, such as a school. For Bergen-Belsen, use the caption and date to confirm that the scene depicts the postwar DP camp [S131 @2026-12-11]. Check the Rosensaft Bergen Belsen Collection, O.70, for further photographs and films [S132 @2026-12-11].

**Wartime Warsaw ghetto photographs.** In the available excerpt of Yad Vashem’s *Flashes of Memory* panel on Jewish photography in the Warsaw ghetto, the credit to the Joint and the Warsaw ghetto Judenrat applies to one 1940 album. Check which photographs belong to that album before assigning its credit to a reproduction. Record the album credit and the individual caption separately. Use the scene as historical context unless its caption or another record supports the proposed person or setting. The source description is based on the available excerpt. [S268]

**Bergen-Belsen child-care footage.** According to the transcript excerpt, the presenter credits the Joint with the scene showing babies [S130† @2026-12-11]. Check the American Jewish Joint Distribution Committee (JDC) Archives’ *Belsen Footage*, item 1110272 [S133 @2026-12-11]. The JDC film list describes child-care footage in the 1946 reels 1–4 [S134 @2026-12-11]. Match the scene to a reel and timecode before citing a film title. Verify any fundraising purpose from production documentation.

**Photographs missing from a Yad Vashem Page of Testimony.** If the family previously submitted the photograph, consider a catalogue error. In the recovery described by CompGen, the photograph was missing from the testimony page and survived in the archive under an incorrect catalogue entry [S240] [S241] [S242].

Search the [Photo Archive](https://collections.yadvashem.org/en/photos) separately from the testimony result [S243 @2026-12-12]. Start with the historical place or subject to catch entries filed under different names.

**Privacy gate:** <!-- privacy-gate: contact --> A Yad Vashem photograph inquiry sends the user’s name and reply address, the testimony reference and any identifying details included in the message to Yad Vashem staff. Start with the public reference and answer the privacy gate in `SKILL.md` before sending.

If the catalogue search misses, use [Yad Vashem’s contact form](https://services.yadvashem.org/Runtime/Runtime/Form/ContactUsForm?lang=en-US) and give the Page of Testimony reference [S244 @2026-12-12]. Ask whether archive staff can check for a miscatalogued photograph by searching for another copy of the same exposure.

**Privacy gate:** <!-- privacy-gate: upload --> A reference-image upload sends the family’s copy, any inscriptions or retained metadata, and the likenesses of everyone shown, including anyone who may be living, to Yad Vashem staff. Answer the privacy gate in `SKILL.md` for this transfer before sharing the file.

If staff confirm they can search for the same photograph by whole-image matching, upload the cleared copy through the route they specify. Use the available copy even if it is low quality, as in the 2023 recovery [S240] [S241]. Have a person compare the shortlist with the family copy. Accept a match only when framing, background or other non-facial details establish the same exposure. Record any sitter recognition as that person’s attributed claim.

**Polish Independence Day photographs.** Choose the gallery caption that matches the person, military unit, venue or event. According to the gallery’s indexed captions, the Radom field Mass is listed under `3/1/0/6/3030/1` [S143† @2026-12-11]. Enter the full reference in the *Sygnatura* field of [Szukaj w Archiwach Advanced Search](https://www.szukajwarchiwach.gov.pl/wyszukiwarka-zaawansowana) and search at object level. If that misses, search for the unit using the reference without its final segment, then match the object number and description to the gallery caption [S144 @2026-12-11]. Use 11 November 1930 for the date of the Radom parent unit `3/1/0/6/3030` and check the item for its own date [S145 @2026-12-11].

**Prewar Lemko photographs in the Illustration Archive.** According to the conference transcript excerpt, the presenter points to the *Ilustrowany Kurier Codzienny* illustration archive [S176† @2026-12-12]. Open the National Digital Archives’ [fonds 3/1/0 in Szukaj w Archiwach](https://www.szukajwarchiwach.gov.pl/zespol/-/zespol/55702) [S177 @2026-12-12]. Search *F - Folklor* (`3/1/0/12`) under `Łemkowie` and by village or district for photographs of residents [S178 @2026-12-12]. For work scenes, search *G - Gospodarka narodowa* by occupation. For ceremonies, search by event in *F - Folklor* and *R - Wyznania religijne* [S177 @2026-12-12]. Browse *U - Architektura i urbanistyka* (`3/1/0/9`) by village name for settlement and church views [S179 @2026-12-12]. Log the series separately and label photographs of unnamed residents as local context.

**Library of Congress.** For a place or subject covered by the Library of Congress, search Digital Collections [S47 @2026-11-20] [S57 @2026-11-20] and the Prints & Photographs Online Catalog [S48 @2026-11-20]. Record description-only hits separately from images you opened. When the online catalogue leaves a gap, check the division’s on-site finding aids and picture files [S48 @2026-11-20].

**Saxon industrial workplaces.** For historical workplace documents, follow the [*Sachsen at Work* project](https://www.factsandfiles.com/projects/sachsenatwork/) highlighted by Günter Junkers [S193 @2026-12-12] [S194 @2026-12-12]. Check its separate Foto Run for industrial photographs [S195 @2026-12-12]. Search for Eugen Nosko among the [Deutsche Fotothek records in the Deutsche Digitale Bibliothek](https://www.deutsche-digitale-bibliothek.de/organization/CJY7MSLPOPB7FTPC7JM5K2GGM5PBGLYI) [S197 @2026-12-12]. Check for the series title *Industrieproduktion der DDR von 1967 bis 1984* and read the occupation, named enterprise and place fields separately [S196 @2026-12-12]. Log the project selection and the catalogue search separately.

**Privacy gate:** <!-- privacy-gate: contact --> A museum inquiry sends the user’s name and reply address, the exhibit reference and any details about people named in the inquiry to museum staff. Use public exhibit references and answer the privacy gate in `SKILL.md` before sending.

**Museum exhibits and off-display photographs.** According to Lisa Lisson’s guide, start with local-history exhibits that cover the ancestor’s period, occupation or cause [S51†]. Browse the photographs on display and follow their credits to the holding collection. Use the exhibit title and any item numbers to ask the museum curator about related photographs off display [S54]. Log what you actually examined on each surface.

**Tomsk brewery family photographs.** For Karl or Robert Krüger, include the [Tomskoye Pivo factory museum](https://tomskbeer.ru/about/museum) as a separate search surface [S245 @2026-12-12] [S246 @2026-12-12]. Look for the photographs and personal objects contributed by a descendant, as described by the museum’s founder [S247 @2026-12-12]. Some of the prints are copies. Record an original or copy designation only when the item documentation supplies it [S247 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A Spanish Fork DUP Museum inquiry sends the historic building name or location and date range, along with the user’s name and any reply address, to museum staff. Omit current occupants and private family details. Answer the privacy gate in `SKILL.md` before asking.

**Spanish Fork house photographs.** Check both repositories suggested in Diana Elder’s post [S150 @2026-12-11]. Search the Utah Historical Society’s Digital Collections, including Classified Photographs, by historical place and building name [S153 @2026-12-11]. Ask Spanish Fork DUP Museum staff about photographs held off display [S151 @2026-12-11] [S152 @2026-12-11]. Log the two searches independently so a miss in the state collection leaves the local holdings open.

**Privacy gate:** <!-- privacy-gate: contact --> A library inquiry discloses the research location and period, any family details supplied and, if sent remotely, the user’s name and reply address to local-history staff. Start with the historical place and date range and answer the privacy gate in `SKILL.md` before making the inquiry.

**Off-shelf library photograph files.** According to Anna Rose Johnson’s interview, ask local-history staff for photograph files kept off the public shelves [S69†] [S70]. For a house, ask specifically for files of unidentified buildings and browse them even when the catalogue has no address match [S71].

**Finnish lighthouse and pilot station photographs.** For lighthouses, pilot stations or navigation marks, follow the Flickr route reported in Kaisa Kyläkoski’s blog excerpt [S158† @2026-12-11]. Scan thumbnails in the Finnish National Archives’ [Majakat, luotsiasemat ja merimerkit album](https://www.flickr.com/photos/kansallisarkisto/albums/72157665366536874/) and open relevant images individually [S159 @2026-12-11]. Limit a Flickr miss to the album and search the Luotsi- ja majakkalaitos fonds in Astia separately [S160 @2026-12-11].

**Finnish Maritime Administration panoramas.** Consult the *Akti* 1/2011 collection survey discussed by Kaisa Kyläkoski [S208]. According to the survey passage she quotes, the collection included 59 nitrate panorama negatives from 1903–1904 in a 10 × 30 format [S209†]. If a subject browse fails to bring that group together, use the dates, medium and format to check candidate descriptions and images. Count only items you can match to the group.

**Finna album pages and individual photographs.** Open Turku City Museum’s Anders Ramsay research package for the album scans and follow its separate `VA9901` All Fields search for the individual photographs [S89 @2026-11-22]. Verify collection membership on each result. If a photograph’s record mentions an album under wording absent from the package, use its identifier to locate the album and inspect the scanned page in context. From an album hit, also run the individual-photo search [S88 @2026-11-22] [S90 @2026-11-22]. Log the two searches separately.

**Dublany student albums.** According to the conference transcript excerpt, the presenter suggests looking for students in outing photographs and checking print backs for captions [S176† @2026-12-12]. Browse informal scenes alongside class groups. Look for outings and other student activities in the album views for [the completed *Studenckie lata w Dublanach 1908–1911* lot](https://onebid.pl/pl/fotografie-album-z-fotografiami-studenckie-lata-w-dublanach-1908-1911-r-akademia-rolnicza-w-dublanach-k-lwowa/1888181) [S180 @2026-12-12]. Use the personal-paper references in Jakubiec’s survey of the University of Agriculture in Kraków Archives to look for photographs connected to the Dublany academy or its interwar successor at Lwów Polytechnic [S181 @2026-12-12]. Inspect available print backs and record any name as the caption writer’s attribution.

**SA-kuva captions across catalogues.** If the Finna record for a wartime SA-kuva photograph omits the locality, take the published image number (*kuvan numero*) from the record [S172 @2026-12-11] and look for the same photograph in the [SA-kuva archive](https://www.sa-kuva.fi/static/gallery?name=kuva) [S171 @2026-12-11]. Match the image number and the image before taking a place name from the archive’s caption [S170 @2026-12-11]. Attribute the place name to the caption that gives it.

**SA-kuva photographs by the same photographer.** If the locality is still missing, use the published photographer credit as a keyword in SA-kuva. Where the gallery offers a date filter, start with the exposure date and then widen to nearby dates [S170 @2026-12-11] [S173 @2026-12-11]. In Finna, follow **Hae tekijöistä** (Search as author) from the credit and read the dates under **Valmistus** (Manufacture) on candidate records [S172 @2026-12-11]. Treat places named in those photographs’ captions or place fields as leads for the target photograph.

**Finna dates indexed as subjects.** If the Finna record lists the full exposure date as a subject term, put the photographer in **Author** and the quoted date in **Subject** in **Advanced Search**, using **With all these (AND)** [S170 @2026-12-11] [S174 @2026-12-11] [S175 @2026-12-11]. Copy the date as indexed, including the hyphens in a `YYYY-MM-DD` value. If the date appears only under **Valmistus**, check the dates on the author results [S172 @2026-12-11].

**Finna free-text search for teaching slides.** After a **Subject** search misses a Finnish place or view in Aalto University Archives’ teaching slides, repeat the query in **All fields** [S214 @2026-12-12]. Kaisa Kyläkoski reports finding views by free-text search that a subject search missed [S92 @2026-12-12]. Log both searches before browsing the hierarchy.

**Finna teaching-slide hierarchy.** When subject keywords miss, open Aalto University Archives’ architecture teaching slides and browse the hierarchy, including Helsinki series C48 and urban architecture series C39 (*kaupunkiarkkitehtuuri*) where relevant [S93 @2026-11-22] [S94 @2026-11-22]. Inspect the images for the sought feature and read visible signs and inscriptions even when records share a broad title [S91 @2026-11-22] [S92 @2026-11-22]. Log the series and image range inspected.

**Aalto slides outside the Finna listing.** If the series browse also misses, log the Finna result and leave the slide’s digitization status open. In 2022 the archive told Kyläkoski that some digitized slides were still awaiting cataloguing [S91]. Aalto’s project account separates digitizing the slides from publishing them in Finna [S135].

**Processed Aalto teaching slides.** Use the scan and the catalogue description for slides processed in the digitization described by Aalto in 2022. The archive’s reply reproduced by Kyläkoski says it took catalogue details from the mounts before discarding the slides [S91]. When the catalogue identifies a detail as mount-derived, record it separately from what you can see in the scan, as in the archive’s distinction between digitized images and descriptive metadata [S136].

**Glass negatives in Finna.** If an item search misses, open the full unit record. In ELKA’s Seppo Hyyppä archive, use the scope note and *Aiheet* (Subjects) for *Lasinegatiivit*, unit 3749:122, to decide whether to browse the 129 glass negatives for subjects such as boating or windmills [S96 @2026-12-12]. Use Vaasa, which Kyläkoski reports at group level, as a lead when choosing what to browse [S95 @2026-12-12]. Browse the images filed under the unit. Keep shared places and subjects at group level, and leave the location of an individual image unresolved until its own clues or an independent source place it.

**AI-grouped photograph collections.** Follow Kaisa Kyläkoski’s suggestion to use AI groupings for exploratory browsing [S182 @2026-12-12]. In the American Museum of Natural History’s [photograph mosaic](https://amnh-sciviz.github.io/image-collection/index.html), use the subject or creation-date filter and inspect neighboring thumbnails for similar objects or settings [S183 @2026-12-12] [S184 @2026-12-12]. Treat the groupings as potentially biased leads. Check each candidate’s description in the [collection catalogue](https://lbry-web-007.amnh.org/digital/index.php/collections/show/2) and continue the place and subject searches after a cluster miss [S185 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A crop from the user's photograph goes to bavarikon. Keep the comparison local if the photograph shows anyone who may be living. Remove people, identifying text and file metadata from the crop. Answer the privacy gate in `SKILL.md` and obtain the user's explicit permission before sending it.

**bavarikon motif search.** According to the CompGen post excerpt, bavarikon compares uploaded images to find similar motifs [S235† @2026-12-12]. When upload mode is available in [Image Similarity Search](https://www.bavarikon.de/imagesimilarity), upload the cleared crop of a building or object to find related images in the portal's collections [S236 @2026-12-12]. Treat the results as place or subject leads and check the catalogue record for each candidate.

**Log each surface separately.** For each one, record:

- the collection
- the search or browse mode
- the terms or browse range
- the date
- the result

"No image found" covers only the surfaces you logged. List undigitized manuscript photographs and on-site-only holdings as unsearched, not as negative results.

## Check records that carry a portrait

Some records about a person include that person's photograph, and for some families these may be the only surviving portraits. The record that holds the photograph attributes it; never match it to another image by face. Log each record type as its own surface, and note which copy you inspected: court, agency or family.

- **U.S. passport applications.** Photographs have been required since 21 December 1914. The National Archives holds applications from October 1795 to March 1925; the State Department holds later ones. As a general rule, U.S. citizens needed no passport to travel abroad until 1941, apart from 1861–1862 and 1918–1921, so a missing application is common [S16].
- **U.S. naturalization papers.** Declarations of intention filed from 1 July 1929 have a space for the declarant's photograph, and certificates issued from 1 July 1929 carry the holder's signed photograph [S17], [S18]. The National Archives usually has no copy of the certificate [S19]. The USCIS C-file holds a duplicate, and C-files (27 September 1906 to 31 March 1956) include photographs only from 1929 onward [S20]. A National Archives staff answer states that petitions for naturalization never carried a photograph [S21]. For the request route, see [U.S. immigration search recovery](usa-immigration-search-recovery.md).
- **Alien Files (A-files).** They can contain photographs among visas and applications [S22]. The 1940 alien registration form (AR-2) records a fingerprint and a physical description, not a photograph [S23].
- **U.S. federal prison inmate case files.** They can include identification photographs. The National Archives at Kansas City holds Leavenworth files for 1895 to 1957, and most include a mugshot, with front and side views [S29], [S24]. The National Archives at San Francisco holds Alcatraz files dated mainly 1934 to 1963, with prisoner identification photographs [S25].
- **Soviet internal passports and personnel files.** Under the 1974 Passport Regulation, applicants handed in two photographs, and new ones were pasted in at ages 25 and 45, so one passport can hold portraits from different ages [S26]. To bound the date of each, see [family photograph attribution and dating](family-photograph-attribution-and-dating.md). A workplace personnel file (личное дело) may have a photograph pasted in, but not always [S27]; to find the file, see [Soviet personal-file recovery](soviet-personal-file-recovery.md).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Stockholm police photograph query sends the subject’s given names and surname to Stockholm City Archives. Answer the privacy gate in `SKILL.md` before submitting details about anyone who may be living.

**Stockholm police identification photographs.** Search the documented full name in the **Förnamn** and **Efternamn** fields of Stockholm City Archives’ [*Stockholmspolisens signalementsfotografier 1869–1920*](https://sok.stadsarkivet.stockholm.se/Databas/stockholmspolisens-spaningsfotografier-1869-1920/Sok?sidindex=0). Open the relevant **Se kort** results [S230 @2026-12-12]. Record the card’s *Bild … i databasen* number as the photograph locator even when the URL contains a different number [S231 @2026-12-12], following the locator reported in Kaisa Kyläkoski’s post excerpt [S229† @2026-12-12]. Compare the card’s written birth details with independent records before attributing the portrait.

**Privacy gate:** <!-- privacy-gate: contact --> A congregation inquiry sends the user’s name and reply address to the congregation and may disclose the religious affiliation of relatives named in it. Start with the congregation name and edition years, and answer the privacy gate in `SKILL.md` before sending.

**Congregation histories and pictorial directories.** According to Lisa Lisson’s guide, look in published histories for early members, leaders and groups such as choirs or children’s programs, and in pictorial directories for family or individual portraits [S51†] [S52]. Browse both kinds of historical publication. Ask an operating congregation which editions it holds. For a closed congregation, check local libraries and the denomination’s regional or diocesan archives [S52] [S53].

**Revolutionary War veteran portraits.** For a veteran who lived into the 1860s, check Elias Brewster Hillard’s *The Last Men of the Revolution* (1864) [S112], the book cited by the presenter according to the saved transcript excerpt [S110†]. Search the biographical sketches by name and browse the captioned portrait plates separately, even if the veteran died before publication. Cite the edition and the page or plate. The book includes Daniel Waldo’s sketch and portrait even though Hillard reached him too late to interview him [S111] [S112].

**World War II service photographs.** For a service member, browse military photograph collections and yearbooks for the documented unit and period [S49]. For a U.S. Army unit, search under its parent formation at the time and its campaign locations as well as the unit’s name [S50]. Label group images as context unless a caption or other documentation links the person to the image. Record the identification as an attribution.

**U.S. military photographs by collection type.** Browse the National Archives’ World War II photo guide by service branch or subject and follow the item identifiers to the catalogue [S97 @2026-11-22] [S98 @2026-11-22]. Check the Still Picture Branch’s military-personnel guide for the scope of official portrait holdings. For a routine training portrait, training group photograph or yearbook, look beyond that branch, whose holdings exclude those training products [S99 @2026-11-22] [S100 @2026-11-22].

**Queensland World War I soldier portraits.** Search MyHeritage’s Queensland soldier portrait collection by the soldier’s name [S99 @2026-11-22] [S102 @2026-11-22]. Record the publication date and source with the portrait and use them to retrieve its issue in *The Queenslander* pictorial supplement [S101 @2026-11-22] [S103 @2026-11-22].

## Add family-uploaded memorial portals in former Soviet cases

For a person from the former Soviet Union, memorial portals filled by families are a separate surface for a person photograph. Choose them by case type and search each with its own search:

- **WWII participants:** Бессмертный полк (Immortal Regiment, moypolk.ru), whose veteran stories carry portraits [S8], and Дорога памяти (Road of Memory, 1418museum.ru, formerly foto.pamyat-naroda.ru), a Russian Ministry of Defence project that collects participants' photographs [S9]. Road of Memory's participant-search link was a placeholder when checked on 2026-11-02; working person search was not verified. Treat it as an unsearched lead until an actual search or browse surface is available, and do not count an unavailable search as a name miss.
- **Repression victims:** Бессмертный барак (Immortal Barracks, bessmertnybarak.com), which describes itself as collecting documents and photographs of victims [S10].
- **Deported or dekulakised families:** add local publications from the place of exile, not only from the place of origin.

Log each portal as its own surface. A family caption on a portal is an attribution: record it as in "Record a proposed identification as an attribution" below, but give its source as the portal's family contributor, with the relationship if the page shows one, never the contributor's name; and never compare faces.

**Privacy gate:** <!-- privacy-gate: contact --> A message through a portal's contact form reaches a living relative who keeps the page and may disclose the user's family details; answer the privacy gate in `SKILL.md` before sending it.

These portals concern living families. A Бессмертный полк page names the relative who keeps it, with their relationship, a contact form and sometimes a phone number [S28]. Record the person and the story, never collect contributors' names or contact details, and use a portal's contact form only when the user asks to make contact.

## Search auction and marketplace lots

Old photographs are also sold through online auctions and second-hand marketplaces: a 2022 commodity-evaluation study built its sample of 100 artistic, historical and scientific photographs from those put up for sale at the Violity auction [S30]. Log each such site as one more surface, covering completed sales as well as open lots, and run the place, studio and surname terms used on the repository surfaces. A seller's description is a claim to test against other evidence, like a donor's identification; record the lot number and page address as the item locator. If a lot includes papers of people who may be living, note only what the question needs.

On Meshok, checked 2026-11-08, keyword search matches lot titles only, so also browse its catalogue categories; a separate option searches successfully completed lots [S31 @2026-11-08] [S32 @2026-11-08].

## Keep each statement about the image separate

For every candidate image, record these as separate fields:

- **Photographer’s original description.** Separate the caption, date and place transcribed from the original from fields supplied later. The 2021 Frith demonstration shows both kinds of information [S6].
- **Holder-added coordinates.** Record who supplied the location and its precision. In the Frith demonstration a named landmark could be placed more precisely than a party on a mountainside [S6].
- **Recorded donor.** Copy the donor attribution attached to the item [S4]. Distinguish who deposited the photograph from who first identified the sitter, and note any missing link between them.
- **Nearby-place images**, labelled "local context only". A view of the next village or the town centre does not show the ancestor's house or the ancestor.

**Negative wrappers and reported viewpoints.** If the catalogue gives a viewpoint, compare it with the collection article and any writing on the negative’s protective paper. Kaisa Kyläkoski quotes a boat-harbour viewpoint for the 1893 Bogskär negative `Uaba:109` [S208]. According to the *Akti* account she quotes, a Bogskär view was taken from *Eläköön*, and the protective paper gives a distance of about 200 metres [S209†]. Match the exact exposure by reference or image before assigning the vessel or distance to a catalogue item. Attribute the inscription to the article if you have only its reading.

**Riis stereograph series.** In the Helsinki City Museum’s Finna catalogue, search `Riis, Charles` and check for *Stereokuva* under *Valmistus*, as on the [old railway station record](https://www.finna.fi/Record/hkm.HKMS000005:km0000lrez) [S216 @2026-12-12]. When the description supplies only the scene, enlarge the full card and check the mount for the series wording Kaisa Kyläkoski transcribes, *Finnische Ansichten – Finska Wyer – Views of Finnland – Vues de Finnlande* [S215 @2026-12-12]. For comparison, open the museum’s [university stereograph reproduced on Ajapaik](https://ajapaik.ee/photo/176648/keisarillinen-aleksanterin-yliopisto-helsingin-yliopisto-paa/) [S217 @2026-12-12]. Transcribe the wording from each readable mount before adding the view to the series.

**Unnamed people in collection descriptions.** When a collection description gives only a role shared by several people, keep the association at collection level and leave the person unnamed until a record ties one candidate to the collection. For the ELKA negatives Kyläkoski describes as associated with an unnamed founder of Lassila & Tikanoja [S95], keep both Josef Lassila and Frithjof Tikanoja open as candidates [S189].

**A wife unnamed in the caption.** When a historical photograph caption names a man and identifies a second sitter only as his wife, check his published biography for her name. According to Kaisa Kyläkoski’s post excerpt, a biography supplied the name a museum caption omitted [S248†]. Test the candidate against the exposure date using the date of the marriage, as in the Sagulin entry in the florists’ trade history [S249]. Keep the name as a lead until a source ties it to the photograph.

**Mi’kmaq portrait captions and accession notes.** For a portrait in the Nova Scotia Museum’s Mi’kmaq Portraits Collection, read Image Information and keep any accession note reference separate from the photograph’s reference number. Roberta Estes reproduces captions from two entries [S154 @2026-12-11]. For MP0182 (N-10,810), attribute the identification of Molly Muise to Fort Anne accession note BA19.6.1 [S155 @2026-12-11]. For MP0188 (N-5488), record that the museum says the skirt at left was made for Marie Antoinette Thomas and leave the wearer unidentified [S156 @2026-12-11] [S157 @2026-12-11].

**Applied color in Shabelskaya costume photographs.** Check the print’s medium for the added color reported in the Dzen excerpt [S138† @2026-12-11]. When the museum labels a print *фотография ч/б раскрашенная*, record the color as applied [S141 @2026-12-11]. For a Tula costume, check the Russian Ethnographic Museum’s monochrome group 8764-761-843 for an uncolored print of the same exposure [S142 @2026-12-11]. Establish a match before comparing the copies. Leave the original garment colors unresolved unless a source establishes them.

**Retzius’s 1873 portraits from Karelia and Häme.** When describing an item, record that the portrait was made for Gustaf Retzius’s physical anthropology research [S108] [S109]. Attribute to Museovirasto its assessment that the project’s research premises were racist. Treat the project’s racial classifications as claims of the researcher and keep them out of the evidence for the sitter’s ancestry [S109].

## Record a proposed identification as an attribution

If the user or a relative recognises someone, record it as that person's attribution. Give:

- who made it
- when
- the basis they state: their own comparison with a family photo of known provenance that they hold, a store name, a group roster, the date or the setting

Do not compare faces yourself and do not name anyone from appearance. Resemblance is never evidence on its own: a recognition stays an attributed claim until documents support it. Record who made the attribution, when, and the provenance of any family photograph they cite [S7]. Keep AI-enhanced or generated faces out of comparisons.

**Privacy gate:** <!-- privacy-gate: publish --> A suggested metadata correction makes the names of people in the photo public in the holder's catalogue, and some sitters may be living; answer the privacy gate in `SKILL.md` first.

Offer a supported identification to the holding institution as a suggested metadata correction. Supply the item reference, the proposed name and its documentary basis [S2], [S5]. Preserve the original caption and record the holder’s response separately [S45].

**Privacy gate:** <!-- privacy-gate: contact --> A record feedback message sends the item identifier, the detail under review, any information about people named in the message and any reply address supplied by the user to Finna and the holding archive. Apply the privacy gate in `SKILL.md` before sending.

**Finna record feedback.** If a teaching-slide description needs review, open the individual record and use its feedback form to identify the image and the specific field or detail that needs checking. Keep the item identifier and proposed correction or question in the research log [S91 @2026-11-22] [S93 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: contact --> An original-photo inquiry shares the user’s name, reply address and item reference with the Dead Fred archive. A claim may also disclose the user’s mailing address and relatives’ names or relationships. Answer the privacy gate in `SKILL.md` before sending either message.

**Request a Dead Fred original.** For a documented, deceased direct ancestor, ask Dead Fred whether it holds the physical print, the distinction reported in the founder’s 2022 interview [S66† @2026-11-21]. If the archive confirms it owns the print, request the original through FAQ 7 at <joe@deadfred.com>. Give the item reference, the user’s relationship to the sitter and the user’s mailing address. The archive offers those originals free of charge [S67 @2026-11-21] and says it retains the digital image and requester’s contact information [S68 @2026-11-21]. For a contributor’s scan, record the digital item and any documented holder [S68 @2026-11-21].

## Return

- **A coverage log** by repository, collection and surface: photo database, each photographer collection, finding aids, county or society sites, records that carry a portrait (with the copy inspected), memorial portals. Mark each surface as browsed, searched or not yet searched.
- **Candidate image records**, each with:
  - the stable item locator
  - the original caption and date
  - the donor
  - holder-added coordinates, flagged approximate
  - any "local context only" label
- **Any proposed attribution and its basis**, kept separate, plus an optional draft metadata-correction suggestion.
- **For a Riddarhuset portrait search:** the exact family/rank/number/branch candidates,
  each search surface and object filter, linked card/front/back locators, literal
  identification statements and unresolved branch, object or reverse gaps.
