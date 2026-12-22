---
id: "maiden-name-recovery"
title: "Recover a woman's maiden name behind her married name"
summary: "Find a woman's birth surname when records give her husband's, through marriage, children's, census, newspaper, probate and U.S. Social Security records and Italian, Chinese and Japanese naming customs."
kind: "records"
scope: {"platforms": [], "tasks": ["bride married as a widow under an earlier husband's surname", "mother-in-law or brother-in-law in a census household", "Chinese woman recorded as Shee", "GRO birth index mother's maiden name", "SS-5 or NUMIDENT copy for a deceased woman"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MAIDEN-NAME-RECOVERY-01", "text": "A bride's surname on a marriage record is the name she used at that marriage."}, {"id": "MAIDEN-NAME-RECOVERY-02", "text": "Search her Italian civil records under her maiden name, never only under her husband's surname."}, {"id": "MAIDEN-NAME-RECOVERY-03", "text": "Read a name such as Leung Shee as a woman surnamed Leung, not as a given name."}, {"id": "MAIDEN-NAME-RECOVERY-04", "text": "Do not treat a miss as evidence that she never applied."}, {"id": "MAIDEN-NAME-RECOVERY-05", "text": "keep the request an unsent draft on the user's device until every item is answered"}]
handoff: ["evidence-proof-judgment", "newspapers-com-search-recovery", "usa-immigration-search-recovery", "japanese-koseki-honseki-recovery", "french-canadian-register-recovery", "dutch-civil-church-record-recovery", "philippine-surnames-and-registers", "us-church-record-custody", "burial-evidence-packet"]
checked: "2026-11-16"
checked_basis: "read 2026-11-16"
capabilities: {"browse": ["civil-registration indexes, locality guides, historical divorce files, census images, newspapers, probate and land records, Social Security indexes, First Families rosters, historical military pension files, parish and burial registers, published local and family histories"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "Research method", "group": "Search coverage and name searches", "order": 100}
---

# Recover a woman's maiden name behind her married name

Use this recipe when a woman appears in records only under a husband's surname, as "Mrs." with his name, or as someone's wife, mother or widow, and you need her birth surname to reach her parents. Check first which surname her country's record-keepers used. Then work through the records that had to name her birth family: her marriages, her children's registrations, her household, newspaper notices, probate and land records and, in the United States, Social Security applications [S1]. Every surname you recover is a candidate until independent records agree; take identity and kinship rulings to [evidence/proof judgment](evidence-proof-judgment.md).

If she may be living, apply the [Living people rule](../SKILL.md#living-people): stay with the family-history question and the records the user supplies, and do not use people-search or contact-aggregator services to find her or her relatives.

## Contents

- What goes wrong
- 0\. Check the naming custom before searching
- 1\. Read birth and death registrations
- 2\. Rebuild her marriage chain, latest marriage first
- 3\. Read the household for her relatives
- 4\. Search newspapers under her husband's name
- 5\. Read probate and land records for her as a relative
- 6\. U.S.: read the Social Security application
- 7\. Check published histories and First Families rosters
- 8\. U.S.: read the widow's military pension papers
- Return packet

## What goes wrong

- Reading the bride's surname on a marriage record as her maiden name. A bride's surname on a marriage record is the name she used at that marriage. If she had married before, it is probably a previous husband's surname, not her maiden name. [S7], [S8]
- Searching a woman from Italy or China only under her husband's surname. Italian records refer to women by their maiden name in most documents, and Chinese women traditionally kept their own surname. [S20], [S22]
- Reading "Shee" in an English-language record as a given name. It transliterates 氏, "Ms". [S22]
- Taking a census mother-in-law for the current wife's mother without checking. She can be the mother of an earlier wife. [S12]
- Treating a miss in the Social Security indexes as proof that she never had a number. [S16], [S19]

## 0. Check the naming custom before searching

Decide which surname each record type used before you choose search terms.

If a tree lists `Unk` as her surname, consider “unknown” as a possible reading, according to the presenter’s advice [S137†], [S138]. Leave her birth surname open and use `Unk` as a surname only if an independent record supports that spelling for her [S139].

**Württemberg.** In the *Hausmutter* column of a historical parish family table, read `g.` or `geb.` between her given name and surname as *geborene* (“born”) [S135], [S136]. Record the surname that follows as her stated birth surname. Keep the abbreviation out of her given-name field.

**Italy.** Italian records refer to women by their maiden name in most documents, even after marriage [S20]. Search her Italian civil records under her maiden name, never only under her husband's surname. On a passenger list, a married woman might be listed under her maiden name, a custom Family Tree Magazine calls more prevalent in Catholic countries [S21]. Her children should be under their father's surname, so when you know only the husband's surname, find the children on the manifest and read the woman travelling with them [S21]. Many Italians emigrated, so search immigration records for her too [S1]; take the arrival to [U.S. immigration search recovery](usa-immigration-search-recovery.md).

**China.** Chinese women traditionally kept their own surname after marriage, and records often give a wife only that surname [S22], [S1]. Clan genealogies usually record a wife only by surname and rarely include daughters [S23]. Read the surname a husband's genealogy gives his wife as her birth surname, and do not expect her father's genealogy to list her.

In English-language records, "Shee" can transliterate the Cantonese use of 氏, an indicator that can follow a woman’s surname [S22]. Read a name such as Leung Shee as a woman surnamed Leung, not as a given name. Search the surname and the husband’s English-language naming form separately. The National Archives at Riverside identifies Leung Shee as Mrs. Tom Ah Quin in its description of testimony for her son Henry Quin’s travel application, dated 5 January 1921 [S24]. Compare the family members and case before linking the entries.

**Korea.** For a historical Korean clan genealogy (*jokbo*), start with the woman’s birth clan if known [S1], [S101], [S102]. Check how that edition identifies married daughters. If it gives a daughter’s husband in place of her own name, use his entry to locate her in her father’s branch [S101], [S102].

**Japan.** For a Japanese wife's birth surname [S1], first establish which spouse changed surname. Article 750 of the Civil Code requires a married couple to share one surname, the husband's or the wife's; in 2017, 4.1% of marriages took the wife's [S25]. Nippon.com's timeline dates the same-surname requirement to 1896 and records that in 1876 a wife used her original family name [S25]. Trace her birth family through the family registers with the [koseki recovery recipe](japanese-koseki-honseki-recovery.md).

Read the registered surname on any Japanese passport already in hand that predates the marriage, and check it against the earlier marriages in §2 [S1 @2026-12-11], [S103 @2026-12-11]. On a passport issued after the marriage, check the printed data page for a parenthetical name labelled “Former surname” and record it separately from the registered surname. That annotation is absent from the machine-readable lines and chip [S103 @2026-12-11].

**Poland.** When a historical record uses the traditional Polish surname forms, read `-ówna` as a daughter’s form and `-owa` as a wife’s form [S37], [S38]. For example, use `Nowakówna` to look for her father’s family under `Nowak`. With `Nowakowa`, search for her marriage to a `Nowak` to reach her birth family [S38].

On a Polish-language memorial, `z` or `ze` can introduce a place or a family name. When it introduces a family name, record it as the birth-family name whether it comes before or after the surname used on the memorial. Transcribe the inflected form and search under the base surname as well [S60], [S64].

Read `z domu` or `z d.` as introducing her birth surname. Record the surname after `po pierwszym mężu` or `primo voto` under the first marriage in her marriage chain [S61], [S62], [S63], [S64], [S65].

**Czech names.** Compare a married woman’s recorded surname with her husband’s to see if it is a feminine form of the same surname [S47]. Check for pairs such as `Nováková` and `Novák` [S48] or `Zelená` and `Zelený` [S49]. If the forms match, keep her birth surname open and search for her marriage under the groom’s surname (§2).

**French Canada.** In Québec Catholic parish registers, search for a married woman under her maiden surname. When you know her only under her husband’s name, find a child’s baptism and read the mother’s surname in the parent fields, then carry that form into searches after her marriage [S50], [S51]. Use [French-Canadian register recovery](french-canadian-register-recovery.md) for the register search.

When following a woman from Québec Catholic registers into English-language histories of the Grande Ligne Baptist mission, also check under her married surname, on its own and with the English form of her given name [S190], [S191], [S192].

**Netherlands.** Search Dutch civil acts made after a woman’s marriage under her birth surname. When searching for a child’s birth or death, use the two parents’ surnames if you know them. For church records, keep any local patronymic or married form in the search alongside her birth surname [S52], [S53], [S54]. Use [Dutch civil and church record recovery](dutch-civil-church-record-recovery.md) to locate the act.

**Spain.** In modern Spanish civil records after marriage, start with the woman’s own surnames as registered at birth [S122 @2026-12-11], [S123 @2026-12-11].

When a social name appears to follow the married form with `de`, check whether the surname after `de` is her husband’s first surname [S122], [S123], [S124]. If it matches, use the surname before `de` as a lead to her own first surname and leave her second surname open until her own records supply it.

**Dominican Republic.** Search civil and parish records under the woman’s own surnames after marriage. Retain both surnames when she has two. If the record appends `de` and her husband’s surname to her own names, keep that married form separately and use her own surnames to look for her birth family [S55], [S56].

**France.** Search French civil-status acts under her own legal surname even after marriage [S1 @2026-12-11], [S104 @2026-12-11]. If an everyday source uses her spouse’s surname, record it separately as a possible *nom d’usage* [S104 @2026-12-11].

In historical French parish registers, take the mother’s own surname in her child’s baptism and the bride’s own surname in her marriage as birth-surname candidates [S158], [S159], [S160]. In a historical civil death act or parish burial entry, use her own surname the same way. Record the husband named in a wife or widow clause separately. If the entry identifies her only by that relationship, leave her birth surname open [S158], [S159], [S160].

**Greece.** For a marriage on or after 18 February 1983 governed by Greek law, start with her birth surname in post-marriage records [S1 @2026-12-11], [S105 @2026-12-11], [S106 @2026-12-11]. For an earlier marriage, check both her birth surname and her husband’s surname in later records [S105 @2026-12-11].

**Iran and Morocco.** Start with her own surname on both sides of marriage in modern Iranian and Moroccan civil records [S1 @2026-12-11], [S107 @2026-12-11], [S109 @2026-12-11]. In Iran, keep her husband’s surname as a possible alternate in records governed by Article 42 of the Civil Registration Law, which permits its use with his consent [S108 @2026-12-11].

**Ethiopia.** In records that use a patronymic, follow her given name and her father’s given name across the marriage date [S1], [S110], [S111]. Use the patronymic as a lead to her father’s given name and check it against a record naming him. Treat a husband’s name used for her as a separate name form [S111].

## 1. Read birth and death registrations

**Privacy gate:** <!-- privacy-gate: request --> A certificate order sends the child's name, the birth details or index reference you hold and the requester's identity to the registration office, and asks for a record that names the child and the child's parents. A child born within the last hundred years may be living. Before ordering a certificate or copy that names such a child, answer every [privacy gate](../SKILL.md#privacy-gate) item and follow its [Record requests](../SKILL.md#record-requests) rule: order only the record the question needs, send only the identity proof the office asks for, and keep the order an unsent draft on the user's device until every item is answered.

**Privacy gate:** <!-- privacy-gate: request --> A request for her own birth extract sends her name, the birth details or act reference you hold, and the requester's identity and any required proof of eligibility to ZAGS. The extract can name her and her parents, who may be living. Answer every [privacy gate](../SKILL.md#privacy-gate) item and follow its [Record requests](../SKILL.md#record-requests) rule before submitting it. Keep it an unsent draft until every item is answered.

If her Soviet-era birth certificate is missing and a Russian civil registration office (ZAGS) holds the act, check eligibility under Article 9 of Federal Law No. 143-FZ [S147 @2026-12-12]. If eligible, request a ZAGS birth extract (справка о рождении), according to the community author’s advice [S145† @2026-12-12]. Read the surname in her own name field [S146 @2026-12-12].

In a Soviet birth act on the form approved in 1969, take her birth-surname candidate from the child’s own field, according to the community author’s advice [S145†], [S148]. Use the surname actually entered even when it matches the mother’s. Check any amendment before deciding which surname was recorded at birth. Under the RSFSR’s 1969 instructions, establishing paternity or registering a name change could lead to amendments and a replacement certificate [S149].

In a modern Russian birth extract on Form 2, read whose statement supplied which parent’s details, according to the community author’s advice [S145† @2026-12-12], [S146 @2026-12-12]. If the form says the father’s details came from the mother’s statement, compare the child’s surname with the mother’s and check for a later paternity entry. Under Russia’s civil registration law, when the parents are unmarried and paternity is unestablished, the child takes the mother’s surname and any father’s surname entered on her statement is copied from hers [S150 @2026-12-12], [S151 @2026-12-12]. Treat the shared spelling as a lead to the mother’s recorded surname and leave paternity open.

Search the birth registration of every child, not just one [S1]. In England and Wales the birth certificate gives the name and maiden name of the mother [S2]. Record the maiden name each registration gives, child by child, with its locator. Treat a differing name as a conflict to resolve: it can be a previous married name or a different mother.

Read the mother’s name in the parent fields of each child’s baptism. Include children from every marriage and those who died young when you check the children’s birth, baptism, marriage and death entries for her surname [S72], [S75].

For an Ethiopian Orthodox Tewahedo baptism, check the church’s published access information for the parish and year [S1]. Where a child’s entry is available to read, look for the mother in the parent fields. The church’s 2017 constitution specifies recording parents’ names [S112]. Log an inaccessible register as a coverage gap.

In a late-imperial Russian Orthodox baptism that identifies the mother as the father’s wife, copy the father’s and each godparent’s names with the surnames actually written [S182], [S183]. If only the father’s clause gives a surname, leave her stated surname blank. If her clause repeats his surname, record it as her name form during the marriage. Look for her marriage entry to test her birth surname (§2).

When a late-imperial Russian Orthodox baptism gives the mother’s patronymic but leaves her birth surname open, compare the godfathers’ full names across her children’s baptisms [S85]. If two different godfathers share a surname and all three patronymics derive from the same given name, test the men as possible brothers, according to the community author’s hypothesis in the supplied excerpt [S189†]. Use their surname to search for her birth family and leave both the kinship and her birth surname open until other records link her to that family [S86].

When a historical Russian Orthodox marriage entry is missing, compare the given name behind the mother’s patronymic with the godfathers’ given names in her children’s baptisms [S85]. If a godfather’s given name matches, test him as her possible father, according to the community author’s hypothesis in the supplied excerpt [S204†]. Use his recorded surname to search for her birth family. Keep the relationship and her birth surname open until records link her to that family [S85].

In a historical Russian Orthodox baptism, read the mother’s status beside her name. According to the community author’s advice, when the entry describes her as a maiden («девица») and gives her surname, use it as a birth-surname candidate [S96†], [S97]. If the birth is recorded as outside marriage, check the mother’s own description for her marital status [S98].

If a woman signed a family photograph with a different surname from the one on her child’s birth extract, record the signature as her own use of that name [S176]. Where her own historical Russian Orthodox birth or baptism entry gives her father’s surname, compare it with the signed surname, as reported in the community excerpt [S175†], [S177]. Use a match as a birth-surname lead and confirm that the parish entry belongs to her before assigning the surname.

If a Russian Orthodox marriage entry omits the bride’s surname, read the godparent fields in her children’s baptisms [S85]. Once other evidence identifies a godfather as her brother, follow him into later records if the baptism omits his surname too [S86]. Use the surname you find as a lead to hers, as reported in the community example [S84†]. Verify that the surname belonged to their birth family before entering it as hers.

If a woman’s nineteenth-century Tula parish entries leave her surname open, identify her brothers through records that link them to the same parents [S86]. According to the advice in the available excerpt [S173†], check the metrical entries of their children and grandchildren for a surname used by their branch. Carry each surname as a lead and check whether it also appears in records of the siblings’ birth household [S86], [S174].

If the parent fields leave her birth surname unresolved, compare the children’s full middle names in birth and baptism records. Test a surname-like middle name as a candidate for the mother’s birth surname, especially in a family that passes names down [S44], [S45], [S46]. Compare it with the maternal grandfather’s surname and other family surnames [S44], [S46]. Search for her under her given name and that surname, then confirm the link to her birth family in an independent record.

If the child’s surname-like middle name does not match a proposed name for the mother, test both grandmothers’ birth surnames as possible namesakes before discarding the clue [S71], [S46].

**Philippines.** In a civil birth record for a child of married parents, use the middle name as a lead to the mother’s birth surname and verify it in her own records. If the record gives no middle name, read the parent and surname fields before applying the convention [S57], [S58], [S59]. Use [Philippine surnames and registers](philippine-surnames-and-registers.md) for the record search.

For a historical New York City birth, read the mother's name on the birth return itself. Look for the maiden-name label under the mother's full name on forms that use it [S26], [S27]. Use the recorded surname to look for her birth family.

In MyHeritage’s Pennsylvania Birth Index, 1900–1920, treat the mother’s surname, when shown, as a candidate. Record any certificate number and verify the surname on the underlying birth record. The index uses automated extraction [S68 @2026-11-22], [S69 @2026-11-22].

Pennsylvania began statewide birth registration in 1906. For an earlier birth, look for surviving local birth registers [S70].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Vermont birth-index search sends the child’s name and any birth date or place entered to MyHeritage. If the query identifies a child or parent who may be living, keep it local until every [privacy gate](../SKILL.md#privacy-gate) item is answered.

For a Vermont birth in 1909 or later, search MyHeritage’s **Vermont, Births** index under the child’s name [S207 @2026-12-12], [S208 @2026-12-12]. Check the indexed birth date and place against the child’s known details before using the mother’s maiden name, where given, as a lead [S207 @2026-12-12]. Compare that surname with the mother’s name on the birth record when you have it [S209 @2026-12-12].

In England and Wales, use the GRO's own online index before buying certificates. The GRO birth index includes the mother's maiden name from the September quarter of 1911, and the online index shows it where available [S2 @2026-11-16]. That online index covers births from 1837 to 1934 [S3 @2026-11-16] and includes the mother's maiden name before 1911 [S4 @2026-11-16]. Do not read the name's absence from an older printed or transcribed index as its absence from the GRO's online index.

On FamilySearch, search her children's death records with her as their mother: enter the child's name, the place and a year range for the death, add a mother relationship with only her given name, and set the record type to Death. The mother's maiden name may appear on the record [S5 @2026-11-16].

When checking the children’s historical death certificates for her maiden name, start with the children whose deaths fall within the certificate series for their place of death, as the gaps reported in Diana Elder’s Texas case illustrate [S140†], [S141]. Texas began statewide death registration in 1903, with uneven reporting into the 1930s [S142]. For an earlier death, check for surviving county and city death registers [S142], [S143].

On U.S. birth and death records for her children, read the form’s label before using a surname as the mother’s maiden name [S9]. Michigan’s birth-certificate guide dates its maiden-name field to 1906 [S35]. On the 2003 U.S. standard death certificate, look for “Mother’s Name Prior to First Marriage” [S34].

Read her own death certificate, when available, for any maiden surname and for her parents’ names [S9]. On a Scottish statutory death entry, look for her father’s surname and her mother’s maiden surname in the parent fields [S42]. For both her own certificate and her children’s, record who supplied the personal details and what that person could have known firsthand [S9], [S34], [S42]. Check how the surviving husband knew her parents’ names, especially if he never met them [S9]. Carry the reported names forward as leads.

If a child’s historical death certificate leaves the mother unnamed or gives only her given name, mark the birth surname as missing and keep checking the other children’s records [S211]. Consider whether the informant lacked her birth surname, according to Emily Garber’s suggestion in the supplied excerpt [S210†]. Use the informant’s stated relationship to assess that possibility [S34].

Add the birth surname reported on a child’s historical death certificate to her local research timeline even when the certificate was made after she died, as Diana Elder advises [S172]. Give the report its own row with the certificate date and locator [S172]. Label the surname as the informant’s statement [S34].

For a married woman in the Subcarpathia civil death registers indexed by JewishGen, search under both the birth and married surnames you know. If an entry does not label the name type, compare the surviving details with her marriage and relatives’ records before assigning the surname to her birth family [S66], [S67].

For a Jewish woman in the German lands whose birth family adopted a fixed surname after her marriage, compare how her children’s birth, marriage and death entries and her husbands’ death entries name her, according to Alex Calzareth’s comparison in the supplied excerpt [S212†], [S213]. Record a form based on her father’s given name separately from a possible birth surname or a surname from her marriage [S213]. Use a brother’s later adopted surname as a lead to her birth family and leave her birth surname open until records establish what she bore at birth [S214].

If her death record gives her maiden name as unknown, look for an earlier death entry for a spouse or close relative that names her. Carry the gap forward until a record supplies the name [S75].

## 2. Rebuild her marriage chain, latest marriage first

**Privacy gate:** <!-- privacy-gate: request --> A marriage-record order sends the couple's names, the marriage date and place, any act reference, and the requester's identity and any required proof of eligibility to the registration office handling the request. The record names the couple and may identify their parents and witnesses or give the bride’s status before the marriage. A marriage within living memory names people who may be living. Before ordering a marriage certificate, a copy of a license or a ZAGS extract, answer every [privacy gate](../SKILL.md#privacy-gate) item, apply the same [Record requests](../SKILL.md#record-requests) rule, and keep the request an unsent draft until every item is answered.

Search each marriage under the groom's name, the place and the approximate date [S1], [S9]. The name the bride gives is the one she used at the time of that marriage [S7]. In England and Wales the certificate states her condition, such as spinster or widow, and her father's name and surname [S6]. A bride who had married before probably used her previous husband's surname; her father's name is then the lead to her maiden name [S8].

On an England or Wales marriage certificate, read “Spinster” in the **Condition** column as the bride’s recorded status of having never married. Use the surname she gave at that marriage as a birth-surname candidate. If the condition records widowhood or a dissolved marriage, trace the earlier marriage. [S215]

When a Russian ZAGS office holds the Soviet-era marriage act and the family lacks the certificate, request a ZAGS marriage extract (справка о заключении брака), according to the community author’s advice [S145† @2026-12-12]. Check eligibility under Article 9 before sending the request. Use the extract for a divorced spouse or a spouse whose marriage was annulled, as Article 9 provides [S147 @2026-12-12], [S146 @2026-12-12].

In a Soviet marriage act on the form approved in 1969, start with the bride’s before-marriage field, as in the register example reported by the community author [S145†], [S148]. Check the bride’s stated marital status. If the act indicates a first marriage, use the surname as a birth-surname candidate. If it indicates an earlier marriage, use the surname to trace that marriage.

In a modern Russian marriage extract on Form 5 or 6, copy each spouse’s surname at entry and the separately assigned surname for each spouse, according to the community author’s advice [S145† @2026-12-12], [S146 @2026-12-12]. Use the given names, patronymics, birth dates and birthplaces to match the spouses across records [S146 @2026-12-12]. For employment details, read the underlying act where its form includes them, as on the Soviet form approved in 1969 [S148 @2026-12-12].

When using a ZAGS extract to check whether the bride had married before, according to the community author’s advice in the supplied excerpt [S184† @2026-12-12], specify the bride’s status before the marriage in the written request for the “Other information” field («Иные сведения») on Form 5 or 6 [S146 @2026-12-12]. Use the status where recorded to decide whether to trace an earlier marriage. For an act governed by Article 29, read whether she had never married, was divorced or was widowed [S185 @2026-12-12].

On Form 6, copy whichever outcome is marked, whether termination, divorce or invalidation, according to the community author’s advice [S145† @2026-12-12], [S146 @2026-12-12]. Use the marked outcome to choose which record to look for next. A termination mark alone leaves the reason open.

For a Muslim marriage in Qajar Iran, read the introduction of the spouses in any surviving marriage contract for the bride’s own name and her father’s name [S1], [S113]. Copy names separately from honorifics [S113].

For a Moroccan Muslim marriage act governed by the 2004 Family Code, read the bride’s family name in the spouse details of the act drawn up by the *adoul* [S1 @2026-12-11], [S109 @2026-12-11], [S114 @2026-12-11].

For a marriage in French-protectorate Morocco, check the French Diplomatic Archives’ 447QO inventory for the town, year and marriage series. Distinguish French consular acts from municipal or civil-control registers and check which population the volume covers. For local originals outside the French holdings, look to the Moroccan locality where the act was registered [S1 @2026-12-11], [S115 @2026-12-11], [S116 @2026-12-11].

For a historical Moroccan Jewish marriage, check community marriage contracts (*ketubbot*) and read the kinship wording on the bride’s side. The National Library of Israel catalogue describes a 1911 Meknes contract that identifies the bride by name and names her father and earlier paternal relatives [S1], [S117].

When a historical unclaimed-estate notice gives a two-part maiden name, copy the full wording and test each surname separately [S90], [S91]. For a possible marriage in England or Wales, search the index under the name of a deceased companion already named in the records and confirm the pairing in the marriage entry [S92]. Compare the surname the bride used there with the surname evidence in her own birth entry [S92]. Keep the extra name unresolved while you test the possibilities reported in the supplied *Heir Hunters* excerpt [S89†], including a compound surname, an earlier marriage, adoption and informal name use.

For a historical U.S. marriage, record each spouse's parents, birth date and birthplace where the forms give them [S80], [S81]. If the certificate leaves the bride's parents unnamed, read any separate marriage return or license application available for inspection [S81], [S82], [S83].

If the groom-name search misses, look up the marriage locality in the FamilySearch Research Wiki. Use its local marriage-record guidance to check which collections to search for that place and year [S9 @2026-11-20], [S36 @2026-11-20].

According to Shelley Bishop’s advice [S74†], [S75], search for a church marriage when the civil search misses. Use [U.S. church record custody](us-church-record-custody.md) to identify the congregation and register for the place and time. Where a traveling preacher served the settlement, look for the preacher’s surviving journal or published register as well [S75].

Read the full description of the bride in a historical Russian Orthodox first-marriage entry. According to the community author’s advice, look for the clause that identifies her as someone’s daughter [S96†]. Copy her father’s name in full where stated and use his surname as a lead if the entry gives none for her [S85].

When comparing an Orthodox marriage entry with a candidate baptism, preserve the surname form given for the bride and the form given for her father in separate fields. If they differ, test the link with the place, age and family details before selecting a search surname [S73].

For a historical New York City marriage, read the bride's and groom's affidavits in the City Clerk license packet for each mother's full maiden name [S26], [S29]. If you have a Health Department marriage certificate for 1908–1937, check for a separate City Clerk record for the same couple [S28].

When a marriage-license transcription gives both spouses the same surname, check the bride's entry on the license image and keep a genuine same-surname marriage open as a possibility. If the image leaves the name unresolved, look for an alternate surname in any autosomal match notes the user has already supplied and test it against independent records [S30].

If those notes give the match’s married surname or leave the name type unclear, compare any parental surnames already in the notes with the candidate family’s surnames [S41]. Use overlap to choose which historical records to test.

Work backwards. When she married as a widow or divorced woman, search for the earlier marriage under her given name, her birth date and the surname she used at the later one [S1]. Repeat until you reach a marriage at which she had not married before; among her marriage records, that is the one that should give her maiden surname [S8].

When the license image gives the bride as “Mrs.” with the groom’s surname, check whether she used that surname in an earlier marriage before entering it as her birth surname [S127]. An earlier husband can be the groom’s brother, as reported in Diana Elder’s case [S125†], [S126].

If two women have similar given names and the same married surname across two generations of a family, reconstruct the marriages of the father and son. Test whether the surname proposed for the mother belongs to the son’s wife, as Roberta Estes suspects in her case [S144]. Assign a birth surname only to the woman whose records support it.

If the maiden surname remembered by the family conflicts with her historical records, read the marriage entries of her documented siblings [S163]. Check whether a sibling’s spouse had the remembered surname, as the community author reports finding [S162†]. Treat a match as a possible source of the recollection and use evidence of her own birth family to establish her birth surname.

For a woman in Soviet-era records, check school-leaving certificates, diplomas and award papers already in the family’s possession, according to the community author’s advice [S145†]. Compare the surname and issue or award date with the marriage chain [S153], [S154], [S156], [S157]. For a duplicate diploma, record the issue date separately from the graduation date [S156], [S157]. A document that predates a later marriage can still give an earlier married surname.

Read the addressee on surviving family envelopes and postcards, according to the community author’s advice [S145†]. Compare the postmark or letter date with the marriage chain and use any relatives named in the message to check the recipient’s identity [S155]. Record the surname as the form the sender used at that date.

If a letter in the family papers gives a surname and initials for the sender, compare the initials with the given name and patronymic of a candidate listed under another surname in a village history, following the comparison reported in the supplied excerpt [S198†]. Check whether the letter sends greetings from the candidate’s sister and whether a card from the same sender is signed with both women’s familiar names [S199], [S200]. Use the agreement as a lead to the writer’s identity and check the proposed birth surname against her marriage chain.

If a deceased woman's marriage ended in divorce, read her case papers for a former surname when you have the papers in hand or they are open for public inspection [S30]. The New Haven County divorce index for 1900–1922 can give a previous husband's surname in its former-name field [S31]. Use the name to search for her birth and census records and check for an earlier marriage before calling it her birth surname.

Read any account of the marriage in the divorce petition or case papers for the names used when the couple married. Check a different surname against the marriage chain before using it to look for her birth family [S75].

In a 1920s ZAGS divorce entry from Soviet Ukraine, check the special remarks for which marriage was ending and which divorce it was [S131]. Check the spouse columns for «В который раз разводится» (which divorce) [S132]. Record the two numbers separately for each spouse where given. If only the divorce number is given, leave the marriage’s place in the sequence open. According to the community author’s advice [S130†], if she kept her first husband’s surname and her birth surname is unknown, use the marriage sequence to work back to her first marriage entry [S127].

In the wife’s name field, look for «урожденная» according to the community author’s advice [S130†], [S133]. Record the surname it introduces as her stated birth surname, separately from the surnames she used before and after the divorce [S133], [S134].

Check the surname assigned after divorce in a Russian Form 7 extract if she may have resumed an earlier name, according to the community author’s advice [S145† @2026-12-12], [S146 @2026-12-12]. Compare that name with the surname before the marriage that just ended. Under the RSFSR’s 1969 instructions a spouse could resume the surname used before that marriage, which could already be a married surname [S149 @2026-12-12]. Use her first marriage or her birth act to test the name as a birth surname.

Keep one row per marriage: date and place, the surname she used, her condition, her father's name, how and when the marriage ended, and the children born to it [S1]. Do not assign every child in the household to the current wife; children with the family surname can be the husband's from an earlier marriage [S12].

When a colonial Maryland conveyance identifies the grantor and his wife in the deed itself, use its execution date to record “married by” in the marriage chain [S168], [S169]. Keep the recording date separate and leave the wedding date open [S169], [S170]. If a narrative and abstract give different dates, compare the deed’s dated clauses and recording endorsement before setting the bound [S168], [S170].

When a child’s historical birth entry names both parents and the mother’s given name matches that of the father’s later widow, carry the mother’s surname forward as a candidate for the widow’s birth surname, according to Kaisa Kyläkoski’s proposed inference [S119†]. Check intervening marriages and burials for successive wives with that given name [S120]. Use poll-tax rolls that leave wives unnamed to trace the household, and establish the wife’s identity and the span of the marriage from other records [S121].

## 3. Read the household for her relatives

Read the household for her relatives [S1]. The 1850 U.S. census was the first decennial census to collect the names of every free person in each household, so before 1850 expect the head of household alone by name [S10]. The 1880 schedule records each person's relationship to the head of the family [S11].

Read each in-law’s relationship relative to the census household head. Compare earlier returns and reconstruct each marriage before treating a mother-in-law’s surname as the current wife’s birth name. In Haddad’s example Mary Dietrich appears in Henry Thoss’s household with Alma in 1930 and Eleanor in 1940. Alma’s burial record identifies Dietrich as her parents’ surname [S12]. A brother- or sister-in-law can also be the spouse of the head’s sibling, and a mother may have remarried under a different surname [S9]. Record names, ages and birthplaces as leads and test them against the marriage chain (§2).

If someone with a different surname lived with the couple, investigate whether that person was a parent of the wife even when the census gives no usable relationship [S30]. Trace the person in other records before adding their surname to her list of candidates.

If the family stayed at one address and you have its Soviet house register (домовая книга), check the name column for other surnames and compare earlier and later entries, according to the community author’s advice [S145†]. Match her given name, patronymic, birth details and apartment where given [S152]. Use the dates to place each surname in her timeline and check the marriage records before assigning either as her birth surname.

In Russian Empire research, if a family account identifies a deceased woman only as the sister of a named man, start with his given name and surname in revision lists and parish registers, as reported by Yulia Novozhilova [S87†], [S88]. Look for his parents’ household in revisions that list women, then check whether a daughter in that household matches parish entries that name the woman’s spouse or children [S86]. Keep the surname as a candidate until the records link her to that family.

When a Russian Orthodox baptism names a godmother under her husband’s surname [S85], as reported in the community account [S128†], check the candidate birth household in a revision that lists women and predates her marriage. Look for a daughter with her given name, patronymic and a compatible age [S129]. Treat the daughter as a candidate and test the link in a marriage entry or a marriage-out note that names the husband [S85], [S129].

When tracing a divorced or widowed woman in censuses before her next marriage, search under both her last married surname and any candidate maiden surname. If the entry uses a different surname or lists her as single, check it against the dates and names in her marriage chain [S39].

If an older widow lives with an unfamiliar household head, test whether another adult in the household is her child. Trace a possible daughter’s marriage to check whether the head is the widow’s son-in-law. If the woman died while her children were young, follow each child into the next available census and test any new household for her parents or a sister [S75].

If a child died young, check the plot register or a gravestone transcription in burial order for the people buried with the child. Test whether the adults in the plot were maternal grandparents before carrying their surname forward as a candidate [S75]. Use [burial evidence](burial-evidence-packet.md) to capture plot and register locators.

When an Irish family demonstrably repeats a distinctive naming sequence, compare daughters’ given names in birth order across nearby census households, as reported in Eliza Watson’s interview [S77†]. Reconstruct the order with birth or baptism entries and use a repeated sequence to choose which possible sisters’ marriages and parentage to check [S78], [S79].

## 4. Search newspapers under her husband's name

Search engagement and wedding notices with the groom's name, the place and the approximate marriage date [S1], and look for marriage-license items and other articles that name husband and wife together [S14]. Search her obituary and her husband's: a woman's obituary may give her maiden name or name a parent, a brother or an unmarried sister [S9]. A brother or an unmarried sister usually carries her birth surname; a married sister does not. Search her as "Mrs." with her husband's given name or initials, for example `"Mrs. * Smith"` or `Mrs Smith NEAR/5 John` [S13]. Use [newspaper search recovery](newspapers-com-search-recovery.md) for search mechanics.

If two women share a given name and married surname, compare the bride’s surname in the disputed husband’s historical wedding notice with the birth surname the tree assigns to his wife, following Diana Elder’s reported comparison [S193]. Log the bride’s printed name with the groom and any stated wedding date and place [S194]. If the surnames differ, keep the women’s records separate and check the marriage chain (§2) before assigning a birth surname.

If an engagement notice gives the bride only by her given name and introduces her as the daughter of a named couple, record their surname as a birth-surname candidate for her [S1], [S118]. Check the candidate against the bride’s own records before entering it as her surname.

Search obituaries of her parents and siblings for a survivor listed under her married name. If the notice identifies her as a daughter or sister of the deceased, test a father’s, brother’s or unmarried sister’s surname as a candidate for her birth surname [S9]. For a mother’s obituary, check which surname the mother used when the daughter was born and whether a later marriage accounts for the obituary surname [S9].

Search short wedding notes in the social column as well as formal announcements. If the couple reached their fiftieth anniversary, search for a golden wedding notice around that anniversary. Record the marriage date and place it reports, parents it names and guests whose relationship to the woman you can test [S75].

Search her children’s obituaries too. Check how each obituary names their mother and any surviving relatives before using a surname as a lead [S75].

## 5. Read probate and land records for her as a relative

When household records name her only as a wife, mother or daughter, turn to wills, property and tax records [S1]. Look for her there as a relative, not as a head of household; widows and single women sometimes appear as landholders or guardians in probate and tax rolls [S13]. Probate can name a decedent's in-laws, and wills list many family members [S15]. Read the probate of each candidate father for a daughter with her given name and her husband's name, and the husband's probate and deeds for her as his widow. A hit is a hypothesis for [evidence/proof judgment](evidence-proof-judgment.md), not a conclusion.

When a birth surname is the only lead to a woman’s family in a nineteenth-century U.S. public-land state, search federal land patents under that surname in the county where records place her household, as Diana Elder did [S201], [S202]. Follow each candidate in land and tax records around the years her household appears, using tract descriptions to match entries [S202]. Record the tract location separately from the patentee’s stated residence [S203]. Leave kinship open on a shared surname and county alone.

If trees give conflicting birth surnames for a woman in colonial Virginia, read deeds for tracts adjoining her household’s land around the time of her marriage [S188]. Use adjoining owners with the proposed surnames to choose whose wills to read for a daughter with her given name, following the search reported in the supplied interview excerpt [S186†], [S187]. Use proximity to rank the candidates and require records that link her to the family.

If a candidate father’s will calls a daughter by her given name alone, check whether her documented husband attested it. Check a proposed sibling’s will for her children and their spouses among the witnesses, as reported in the supplied interview excerpt [S186†], [S187]. Verify the witnesses’ identities and treat the matches as associations while you look for explicit kinship wording.

When testing a proposed sister’s will against the woman’s own will, compare whom the testator calls her sister or brother-in-law with the documented couple. Then match the children named in both wills, as reported in the supplied interview excerpt [S186†], [S187]. Record which parent each will explicitly identifies before using the overlap to link the women.

When colonial Massachusetts town records leave a ward’s mother’s birth surname open, check the guardian’s earlier probate papers for a guardianship petition naming a daughter with the mother’s given name, as in the hypothesis Ashley Morin reports [S180]. Use the daughter’s stated parents and siblings to build a candidate maternal family [S180], [S181]. Verify that the earlier petitioner was the later guardian and that the daughter was the ward’s mother before assigning her birth surname [S180].

If the proposed birth surname comes from successive transfers of the same tract, check the candidate relatives’ wills for wording that identifies her [S168], [S171]. When the deed chain establishes only changes of title and the wills are silent about her, keep the surname as an unsubstantiated lead [S168], [S171].

If a compiled genealogy equates a wife with a same-named daughter in a colonial Maryland will, follow any tract devised to the daughter into later leases [S196], [S197]. Match the tract name and acreage to the will, then compare the lease parties and any stated relationships with the wife’s documented family, following the comparison quoted by Roberta Estes [S195]. Keep the identification open if the leases only connect people to the same tract.

When a historical U.S. will names a wife and a son whose given name matches an executor’s surname, check whether the testator’s marriage record gives that surname for the bride [S161]. If the bride is the wife named in the will and the marriage chain (§2) supports the matching surname as her birth surname, look for records connecting the executor to her birth family. Leave the executor’s relationship open until those records establish it.

Read a historical widow’s own will for a beneficiary she identifies as her brother [S93], [S94]. Trace him under the name in the will and his other recorded name forms into records that name his father [S95]. Use his surname as a lead and check whether his father was also hers before assigning her a birth surname.

Follow payments to heirs in estate accounts and sales of inherited land [S30]. Look for a husband paid "in right of his wife" and read the relationship stated for her [S32]. If the account identifies her as a daughter, test the decedent's surname as a candidate for her maiden name.

When a historical Board of Works property-payment resolution names heirs [S179], compare them with the children in the former owner’s death notice, as Roberta Estes does in her case [S178]. Match the deceased parent and a sibling named in both records to test whether the daughter appears under different surnames. Check her marriage chain (§2) before assigning either surname to her birth family.

## 6. U.S.: read the Social Security application

The SS-5 application asked for the applicant's mother's full maiden name and, at various times, for the applicant's full name at birth, including a married woman's maiden name [S17]. So both her own application and each child's can give her maiden name [S1].

Search the NUMIDENT collection on FamilySearch first. It is free to search, covers deceased people only, and gives parents' names, including the mother's maiden name when available [S16 @2026-11-16]. Search her children's entries as well as her own.

**Privacy gate:** <!-- privacy-gate: request --> An SS-5 copy request sends the applicant's name (hers or a deceased child's), any number you hold, proof of death and the requester's identity to the Social Security Administration, and asks for a record that names the applicant's parents. Before submitting it, answer every [privacy gate](../SKILL.md#privacy-gate) item, follow its [Record requests](../SKILL.md#record-requests) rule, and keep the request an unsent draft on the user's device until every item is answered. Keep the copy that arrives on the user's device.

For a copy of the SS-5 itself, follow the Social Security Administration's process for a deceased person. Its manual directs such requests to its FOIA webpage, releases a deceased person's records when it has acceptable proof of death, such as a copy of a public record of the death, and withholds the parents' first and last names without proof of their deaths; a fee may apply [S18 @2026-11-16]. Send proof of the parents' deaths with the request, or expect their names withheld.

Do not treat a miss as evidence that she never applied. The MyHeritage post notes that only some people applied and that name changes and record errors get in the way [S1]. The NUMIDENT collection covers deceased people only [S16], and the Applications and Claims Index on Ancestry does not include everyone listed in the Social Security Death Index [S19]. Search under each surname in her marriage chain and through her children's entries.

## 7. Check published histories and First Families rosters

For a family that lived in a U.S. state during the period covered by a First Families program, look for its published ancestor roster [S30]. Search under the known husband's name and read any spouse and county fields, as in the 2025 First Families of Ohio roster [S33]. Track the surname as a lead until the underlying records support it.

When a Daughters of the American Revolution (DAR) chapter title suggests its namesake’s birth surname, keep it as a lead, according to the advice in the livestream excerpts [S164†]. Read the chapter’s published history to identify whom it honors and check what source it gives for her name [S165]. Check the surname evidence separately from the approval of the chapter title [S166]. If a DAR lineage paper already in hand gives her surname, trace it to the cited records that identify her birth family [S167].

Check county and town histories for early settlers and church members. Look for biographical sketches under the names of her husband, sons and grandsons in the places where they settled. Search published histories of the family she married into for a surname to test against the underlying records [S75], [S76].

When a compiled genealogy gives a wife’s full name, compare it with the wording in any earlier family letter behind the account, following George Franklin McNeil’s comparison [S205]. If the letter gives only a title and surname, carry forward those words when reporting what its writer said [S206]. Attribute the given name to the publication that supplies it and keep it as a lead [S205], [S206].

## 8. U.S.: read the widow's military pension papers

When her husband served, look for the widow’s application in historical U.S. military pension files under the veteran’s name. Read the supporting papers as well as the declaration [S9], [S40], [S43]. In Revolutionary War and Civil War files, check marriage records, affidavits and family Bible pages for the surname she used and any relatives named [S40], [S43]. Compare the name in those papers with her marriage chain before using it as a birth surname.

For a widow of a War of 1812 veteran, keep a surname inferred from a census housemate or from her appointment as estate administrator as a candidate, even when both records point to the same family. Trace any matching surname in online trees to the record and inference behind it. Count repetitions of that inference as one lead [S99]. Test the candidate against the name the widow or a marriage witness explicitly gives for her before that marriage in a sworn pension or bounty-land declaration or a supporting affidavit [S99], [S100]. Check that name against the marriage chain (§2) and leave her relationship to the other family open unless the evidence establishes it [S99].

## Return packet

- The naming custom applied for her country and period, and the surname each record type should carry.
- A marriage-chain table: one row per marriage with the surname she used, her condition, her father's name, how the marriage ended and its children.
- A child table: each child's birth, baptism, marriage and death entries, the mother's maiden name each gives, and the locator.
- Death-certificate leads with the informant and their basis for knowing each name, where established.
- Household relatives: each in-law with census year, relationship, surname, age, birthplace and locator.
- Newspaper, published history, probate and land leads, each with its locator.
- Application records searched, copies requested or still in draft, and any redactions.
- Pension papers with the file locator and the name and relationship each supporting document gives.
- Each candidate maiden surname with the records that support it, and every conflict left open.
