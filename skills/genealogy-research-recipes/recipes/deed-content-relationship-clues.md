---
id: "deed-content-relationship-clues"
title: "Read deed content as dated relationship, probate, migration and parcel hypotheses"
summary: "Read a deed's type, consideration, terms, parties and parcel for dated clues to heirship, probate, migration or land identity."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "DEED-CONTENT-RELATIONSHIP-CLUES-01", "text": "Every clue here is a dated hypothesis with a stated corroboration need. None is a kinship finding."}]
handoff: []
checked: null
checked_basis: null
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Records by type", "group": "Land, tax, probate and directories", "order": 3740}
---

# Read deed content as dated relationship, probate, migration and parcel hypotheses

Use this recipe once a deed has been retrieved and you need to read its type, consideration, estate terms, party descriptions and parcel description for clues about heirship, probate, migration or land identity. Every clue here is a dated hypothesis with a stated corroboration need. None is a kinship finding.

Overlapping steps live in sibling recipes:

- Retrieving the instrument, comparing the party roster and recording a wife's release paragraph: [land-record recovery](land-index-book-series-recovery.md).
- Following a fiduciary's deed into the court file: [probate case inventory](probate-case-document-inventory.md).
- Reading deed fields from the image rather than from an AI reading: [AI for documentary records](ai-for-documentary-records.md).
- Heir lists, residence-versus-birthplace and every proof ruling: [evidence/proof judgment](evidence-proof-judgment.md).
- Documentary roles and associates: [FamilySearch workflows §11](familysearch-practical-record-workflows.md).

## Contents

- Errors to block
- 1\. Classify the instrument and its jurisdiction first
- 2\. Test the consideration against the local going rate
- 3\. Keep the inheritance trail open when probate is missing or landless
- 4\. Read party descriptions literally
- 5\. Decide parcel identity before linking deeds
- 6\. Pair migration deeds only after excluding namesakes
- 7\. Return a per-instrument clue register

## Errors to block

Do not do any of the following:

- Read a nominal price, a quitclaim, a dower or spouse release, or a shared surname as proof of kinship.
- Stop the inheritance trail because no probate was found.
- Read "of [place]" as a birthplace.
- Join two deeds or a sale and a later purchase on party name and date alone.
- Merge near-identical surnames, or two transactions with the same grantor and the same date.
- Ignore the instrument type and the estate wording.

## 1. Classify the instrument and its jurisdiction first

Before you read anything for family meaning, label each instrument with its type as written. Possible types are a warranty deed, special warranty, quitclaim, disclaimer deed, dower or widow's release, executor's or administrator's deed, or a conveyance that reserves a life estate or creates joint or survivorship tenancy. Copy the operative wording beside the label.

Type limits what the deed can show:

- **Warranty deed.** Guarantees the title against defects [S7].
- **Special warranty deed.** Warrants only against defects that arose while the grantor owned the land. It makes no promise about earlier owners [S7].
- **Quitclaim.** Passes whatever interest the grantor had and does not warrant that the grantor owned anything [S7]. So it does not certify the grantor's share or relationship. A quitclaim tells you the grantor may have had some claim. It does not tell you what the claim was or where it came from.
- **Disclaimer deed.** The signer states that he or she claims no interest in the property. It is used where community property applies. The presenter explains that in Arizona spouses automatically obtained half ownership of real property, so title work sought a disclaimer deed from a spouse not otherwise provided for in the deed [S7]. A disclaimer by a spouse identifies a spouse on that date. It says nothing about parentage.
- **Dower or widow's release.** S2 describes it as the wife's release of her dower interest when her husband sold the land, or the widow's interest after his death [S2].
- **Jurisdiction check.** Before you interpret a spouse's joinder, disclaimer or release, find out from an authoritative legal-history source whether a community-property or dower regime applied in that jurisdiction on the instrument date. There are nine community-property states today, including Texas, Arizona, New Mexico and California. Utah is not one [S7]. That list describes present law. Do not apply it to an older instrument without a dated legal source for that jurisdiction.

- **Lease and release.** When the two instruments convey the freehold, read them as one conveyance [S11], [S12]. Check the release for a recital of the lease and wording that conveys the grantor’s reversion, the right to recover possession at the end of the lease [S12], [S13], [S159]. Read the terms to establish the purpose of the transfer [S12]. For a sale, take the stated sale price from the release and record the lease amount as nominal [S11]. In colonial Virginia, including the Northern Neck and older counties, look for a companion deed for the same tract and parties. Start with the same instrument date [S13], [S160]. Continue up to a year forward from a lease or backward from a release [S11]. Compare the instrument dates with the release’s recital before linking the pair [S159], [S160]. Confirm the form from local deeds outside Virginia [S13].

- **Subleases in Porto notarial books.** Soveral lists subleases from 1742 to 1748 under the Maravedi and Tapada do Bom Jardim *prazos* and cites books in the Arquivo Distrital do Porto, PO5, first series [S312]. Use a named sublessee and the date range to look for an individual instrument among the cited books. Record its own date, parties and property. Identify the principal *prazo* only when the sublease or a linked record supports the match. Leave the individual book and folio open until the deed is located.

- **Succession named in a dowry deed.** For the 27 June 1748 deed, use Soveral’s reference to ADP, PO5, first series, book 191, p. 133 [S312]. In the deed, check the intended spouses and each donor’s stated relationship. Keep the designated successors and tenure wording with each property. Soveral describes the Maravedi holding as a *prazo de vidas* and names Tapada do Bom Jardim as a separate *prazo* [S312]. Look for a later record of succession before entering an actual change of holder.

- **Oil and gas lease term.** In a historical Oklahoma lease, read the term clause for the primary term and any continuation tied to production [S254], [S256]. Check dated evidence of operations against that clause and any drilling or rental terms before assigning an end date [S256].

- **Pipeline right of way.** In a historical Oklahoma contract, read the grant for the right to lay pipe across the tract, the company receiving the right and the stated consideration [S254], [S258]. Enter the right in the parcel history. Require a grant of title before entering a change of landowner and later evidence before recording construction [S258].

- **Wife’s examination in a lease and release.** Read the acknowledgments on both instruments. In a 1751 Virginia pair the wife signed both but was privately examined only on the release [S43]. A 1753 Frederick County transcription likewise puts the private examination on the release [S44]. Check that instrument for the disposition of dower before recording it as missing.

- **Dower set off to a widow.** Read a record setting off dower as a life estate in part of her husband's lands, generally one-third, not as an inherited ownership share she could keep and pass on [S14], [S15]. At common law, do not list the widow as her husband's heir [S16]. Statutes could differ, so check the law for the place and date: Illinois's 1845 statute endowed a widow with a third of the lands of which her husband was seized of an estate of inheritance during the marriage [S17], and the same guide reports that a widow whose husband left no child took one-half of the real estate and all the personal estate outright, and kept her dower [S17].

- **Moiety.** The usual sense is one half, also given for *demidietas* and *dimidietas* [S18], [S19], [S20]. Copy any stated fraction: the term can also refer to equal shares [S21]. An 1848 North Carolina deed conveyed a “two-thirds moiety”, read as two of three equal shares [S22].

- **Deed of trust securing a loan.** In a historical U.S. instrument, record the trustee separately from the borrower and lender, according to the distinction in the excerpt from Michael John Neill’s post [S123†], [S124], [S125]. Copy what the borrower conveys to the trustee as security, any power to sell on default and any terms for releasing the security on repayment [S124], [S125]. Check the effect on title under the law in force at the place and date of the deed [S124]. Look for a matching release or reconveyance to document discharge, or a trustee’s or sheriff’s deed to document a completed sale [S124], [S125].

- **An incomplete conveyance that may secure a debt.** If a family compilation describes a damaged deed, identify which operative clauses survive and which would be needed to distinguish a sale from a mortgage [S201]. In colonial Maryland, align the deed date with the names and dates for the same tract in rent rolls or debt books [S202]. If the grantor stays listed and the grantee appears later, test a mortgage followed by default as one explanation [S201]. Look for recorded security or discharge terms and any later deed or foreclosure proceeding tied to the same debt before deciding what happened [S202], [S203].

- **Release deed.** Read the obligation in the body of a printed release. It may discharge a mortgage [S28] or another right or claim [S42]. An 1882 Illinois release discharged an agreement to pay siblings for land transferred by their parents [S41]. Follow such a recital to the parents’ deed and any probate.

- **Title declaration in a Russian Imperial purchase deed.** In a nineteenth-century *купчая крепость*, read a denial of prior sales, pledges, other dispositions or disputes as the seller’s declaration about the tract at execution, according to the interpretation in the supplied community excerpt [S289†] and the wording of a published period deed [S290]. Check for stated exceptions and seek dated title or court records before treating the tract as clear.

- **Mortgage satisfaction.** In a historical release, identify who owed the debt, who released the lien and who paid if the clause names the payer [S227]. If a representative or assignee signed, record that capacity and identify the original lender from the mortgage [S228], [S229]. To test whether the lender also sold the land, look for a separate deed from that lender to the borrower for the exact parcel [S227], [S228]. Keep the seller’s identity open on the release alone.

- **Hawaiian deeds.** The Registrar of Conveyances records for 1846–1900 may name relatives or heirs and give death dates [S38]. Read the acquisition clause and check leases, mortgages and adoptions in the same books. If a seller conveyed an undivided interest as a grandchild, follow earlier leases for co-heirs and check probate and obituaries for the intervening generation [S37]. Search “heir of” and try a single name in both name fields. Record Royal Patent (R.P.) and Land Commission Award (LCA) numbers to trace the Kuleana petition [S37]. Search with and without initial *Ka* or *Ke* (Kawaiahao/Waiahao) [S37], [S39]. Deeds between Hawaiians are often in ʻŌlelo Hawaiʻi, while corporate transactions may be in English [S37]. Preserve *makua kāne*: it can mean father, uncle, male cousin of a parent’s generation, or the mother’s husband [S40]. See [AI for documentary records](ai-for-documentary-records.md) for help checking a translation.

**Personal property conveyed with business premises.** Read past the lot description for a separate personal-property clause in a historical business-property deed [S154]. Record the furnishings, fixtures and stock expressly included in the conveyance [S154], [S156].

**Date the copy you read.** When a historical deed-book entry leaves the volume’s date unclear, check the opening pages, according to the presenters’ advice in the available excerpt [S234†]. Look for a date on the title page [S235]. Compare any documented copying date with the deed’s execution and recording dates and log each separately [S236]. If the volume gives only the dates of the deeds it contains, leave the copying date open.

**Takeover and lease dates in a Danish farm register.** In the University of Copenhagen’s Jylland estate lease register [S297], record the stated takeover, any earlier date beside the entry fine (*indfæstning*), and the date of the new lease letter (*nfb* in Hørdum’s abstracts) separately [S296]. In the Højvorre entry, the takeover is reported in 1705, the fine is followed by 16 January 1716, and the new letter is dated 24 April 1719 [S296]. Use a dated takeover clause to place the change of tenant; leave the takeover date open if the entry gives only the other dates.

## 2. Test the consideration against the local going rate

Transcribe the stated consideration. If the deed gives an actual price, compare like acreage and land in the same county and period, citing the values used. A below-market price or a promise of lifetime care can prompt a search for the grantee’s relationship to the grantor [S1]. Check the care agreement, estate and other conveyances before attributing the transfer to family ties.

If comparable values are unavailable, enter “not compared”. A lifetime transfer may explain why the land is missing from the estate, even if a probate file exists [S1].

**Other sales by the same grantor.** When testing a possible family discount, check adjacent deed-book entries and the grantor index for the seller’s other sales [S204]. Compare the terms and parcels before using those prices [S205]. If the sales suggest the grantor was selling off a holding, trace what the grantor kept before drawing an inference from any single sale [S204].

A nominal $1 or $10 recital, including “other good and valuable consideration”, can leave the actual price undisclosed [S46]. An index or newspaper notice may repeat the nominal figure [S45]. Read the deed for an actual price. If the recital is all it gives, record the wording and mark the comparison “not compared”. Test family ties using the parties and other records.

**Farm support terms.** Read the support clause or the separate agreement tied to a historical farm transfer. For a Danish *aftægtsaftale*, record who owes the support, who receives it, the allotted living space and access, and the quantity and timing of food, fuel or other provisions [S96], [S98]. In a Finnish *syytinkisopimus*, check for separate beneficiaries, eligibility and end conditions, and anything due when a beneficiary leaves the farm [S99]. Record an unquantified obligation as written and seek evidence of the support actually provided.

**Rent after a farm sale.** When a historical Danish farm sale lets the seller stay, read the deed’s occupancy clause and follow any reference to a separate agreement [S280]. If the terms call for rent, record the dwelling, rental term, amount and payment interval as tenancy terms [S96], [S280]. Check dated residence evidence before recording continued occupancy.

**Payment of the recited sum.** Even when the amount looks like a sale price, enter it as stated consideration. Look for a receipt or a payment entry tied to the conveyance before recording how much changed hands [S154], [S155].

**Payment in kind in settlement notes.** When historical settlement notes describe goods sent as payment for land, match the entry to the deed by date and tract [S285]. Record the goods and quantities in the original units alongside any cash and the acreage the entry gives. Keep the deed’s stated consideration separate. Leave delivery unresolved if the entry only shows dispatch. Calculate a price per acre only when the evidence establishes the value paid and the acreage it covered [S285]. According to the supplied interview excerpt, Sankovitch describes oxen as land payment in a Universal Friends settlement [S284†].

**Payment in an heirs’ quitclaim.** If the deed survives only as an index entry, record the quitclaim as the indexed instrument type [S269]. A Tennessee court found payment for an 1883 quitclaim of a claimed heir’s interest [S270]. Check receipts, estate accounts or court testimony tied to the deed before classifying it as a buyout or an uncompensated release.

**Cash and an assumed purchase balance.** If the cash recital points to an assumed debt, find the assumption elsewhere in the deed. Record the cash and the amount or fraction of the balance assumed, including any interest stated [S254]. Take the undivided ownership fraction from the grant. Use the full consideration for that share in any price comparison [S254], [S259].

**Purchase and resale of the same tract.** Match the legal descriptions and the interest conveyed before comparing the two deeds’ stated consideration [S262]. If both deeds give comparable amounts, record whether the resale deed states a lower amount, as in the comparison reported in the publisher’s episode transcript [S260†], [S261]. Leave actual gain or loss unresolved on the deed amounts alone [S155].

**Conditional payment order in an estate receipt.** When a historical receipt says an order drawn on a third party will settle the price of a tract “if accepted”, record receipt of the order, its amount and the condition [S195]. Check later estate accounts or vouchers for evidence of acceptance and payment of that order [S196]. Keep each unresolved until a record tied to the order documents it. If the receipt names someone already living on the tract, log the occupant and tract as a separate residence clue dated to the receipt [S195]. Use separate title evidence to establish ownership.

## 3. Keep the inheritance trail open when probate is missing or landless

- **Quitclaims among heirs.** When a parent's estate has no will or probate file, search the deed indexes for that parent's land. Look for quitclaims between heirs, or from heirs to a third party. Record each grantor as a possible heir to identify. A married daughter may appear under her married surname [S3]. Being a participant is not the same as being a child. Use [heir lists are not child lists](evidence-proof-judgment.md).
- **Pre-death deed series.** If an estate contains little or no land, search the grantor index before death for parcels divided among several people on the same day for nominal sums [S4]. Record each grantee, share and parcel, then compare them with the heir list or other family records. The pattern alone establishes neither kinship nor motive.
- **Fiduciary deeds.** An executor's or administrator's deed in the chain of title means there was a probate. Use the deed date to go straight to the court record [S2]. Then hand the search to the probate inventory recipe.
- **Life estate or survivorship.** Use this route when a child holds the land after a parent's death and there is no deed or probate at the death. Look back for an earlier deed from the parent that reserved a life estate. Under a life estate the property passes to the remainderman when the life tenant dies. Also look for a joint tenancy with right of survivorship, which passes the property automatically to the surviving tenant or tenants [S7]. Record the conveyance date and the end of the life tenancy as separate events. Do not treat the death as the date title passed. The presenter says that US jurisdictions usually require some evidence of the transfer at the death [S7]. Search the chain of title after the death for it, such as a later conveyance by the remainderman or a recital of the life tenant's death. Do not assume nothing was recorded.

- **Resale during reserved lifetime use.** If the historical deed reserves lifetime use [S181], check any resale before that right ended for the interest conveyed. Use the terms of both deeds and the law in force at the time and place of the sale to distinguish a transfer of the remainder from a sale that gives the buyer immediate possession [S183].

- **Dating a life tenant’s death from later deeds.** If a devise postpones possession until the life tenant’s death, compare its terms and parcels with each later instrument [S180], [S201]. Leave the death date open if a possible mortgage could have covered only the future interest [S201]. Use the last dated act that places the tenant alive, such as signing or swearing to an inventory, for the earliest bound. Use the dwelling and improvements to match a later sale to the devised home tract. Use that deed for a latest bound only if its terms or corroborating evidence establish that the life estate had ended by death [S201], [S183].

- **Sale after a conditional devise.** Following the case reported by Cross in the available transcript [S300†], list the people who could take the land under each outcome named in the will and compare the lists with the deed’s grantors [S301]. Where a possible beneficiary died before the sale, check that person’s estate papers for the successor to their possible interest [S301]. If the grantors cover both outcomes, leave which condition occurred open on the deed alone.

- **Successive divisions of family land.** Identify the parcels each division covers and leave the rest of the parent's holdings unresolved. After matching the land, compare recipients and shares across instruments and record who drops out. Check for separate evidence of possession because the recipients may have left shares unclaimed or farmed the land together after the first division [S164].

- **Survival after a family division.** If the division is the basis for a proposed death date, look for the parent's signature or mark as a witness at a child's later marriage. Verify who signed and date survival from the witnessed event. The father in Estes’s account was named as a witness at a 1747 marriage, after the reported 1742 division [S164], [S167].

- **Lifetime gift to a child omitted from a will.** When a parent's final will omits a possible child, keep the child in the candidate list and look for a deed of gift made during the parent's lifetime [S84]. If the deed books yield no gift, check any family-held deeds already available [S84]. Compare the deed's date, parties and parcel with the will and later deeds. Land already given could have counted toward the child's share [S85]. Keep the reason for the omission open unless the records explain it.

- **Gifts required by a family deed.** Read each condition of a historical family conveyance for beneficiaries beyond the land grantee [S248], [S249]. For each promised gift of personal property, copy the item, any delivery condition and the recipient’s stated relationship to the grantor [S248]. Corroborate the recipient’s identity and the stated relationship in independent records.

- **An heir first named in a later deed.** If a historical will omits the person you seek, follow the landholder’s tract into later deeds. Compare their title recitals with the will to test whether that person took through someone named there [S211], [S212]. If a man on the will’s heir list could be a named woman’s husband or son, compare the list with the deeds’ spousal descriptions. Check an intestacy recital for his child and a related power of attorney for his widow. Use the stated links to test whether the later heir was the woman’s daughter or granddaughter [S211].

- **Oil and gas records after a landholder’s death.** For a historical Oklahoma tract, match later oil and gas leases and royalty conveyances to the earlier deed by the legal description, including any acreage exception [S254], [S257]. Read the full lessor or grantor list. Copy both surnames when a new surname is given and attach any heirship recital to the person it describes [S254]. Check the earlier owner’s estate and intervening conveyances before assigning relationships or shares [S256], [S257].

- **Joint conveyance by heirs.** When several heirs convey together, read the recital for their relationships to the former owner, according to Jacobus’s advice on early Connecticut deeds [S89†]. Copy each stated relationship alongside the person's role in the deed and leave unstated relationships open. A 1780 Norwich deed names the buyer’s wife among the co-heirs and lists two heirs’ husbands among the grantors [S91]. Check the relationships against the estate papers.

- **Child missing from an heirs’ deed.** Check the child’s age on the execution date before interpreting the omission [S169]. If the child may have been a minor, look for a guardian acting for that share or a separate conveyance after the child reached majority [S170].

- **An earlier patent for a possible heir.** When a nineteenth-century Texas land record names a landholder’s heirs and omits a possible child, look for an earlier patent in that person’s name [S266]. Compare the certificates and any assignments behind the claims to establish how the earlier patent was obtained [S267]. Check the estate papers for a record that accounts for the earlier grant when distributing the parent’s interests [S268]. Leave the reason for the omission open on the patent alone.

- **A daughter missing between censuses.** In a historical Pennsylvania case, search deeds distributing her intestate parent’s land for a statement that she was deceased [S197]. Bracket her death with the last dated evidence that she was alive and the date of the deed’s statement. Leave death by the later census unresolved if that interval extends past the census reference date. Copy the children’s and guardian’s names and each stated family relationship. Record the guardian’s appointment separately. Compare the children and any stated share with the partition and guardianship papers [S199].

- **Undivided half interest.** If a deed shows an undivided half interest, test inheritance according to Michael John Neill’s advice in the available excerpt [S129†]. Trace how that holder acquired the share through estate papers and prior conveyances. Two half shares in the same property can have different sources of title [S130].

- **Levy on an heir’s share.** Match the tract, debtor and interest named in the levy or sale order to the deed. Compare the deed’s execution and recording dates with the levy and order dates separately [S169]. Look for the court disposition to establish whether a sale followed. Check the recording law in force at the time before deciding which instrument had priority [S171].

- **Estate sale before the deed.** Look for the date of the historical estate land sale in the deed’s recital and the court’s sale papers [S245], [S246]. Record the sale, deed execution and recording dates separately. Check intervening land-tax lists for the buyer [S245]. Compare the acreage and any legal description before linking an assessment to the tract [S247]. Leave the date of title transfer and the buyer’s residence open on the assessment alone.

- **Inheritance with a missing acquisition deed.** According to the *Research Like a Pro* excerpt, plot the tracts the historical landholder sold and match them by legal description to the original patents [S144†], [S145]. From each patentee, trace later conveyances and estate transfers for a link to the proposed source of the inheritance [S145], [S146]. Leave the inheritance open where the intervening title is unresolved.

- **Heirs' deeds after the widow's death.** When a man died owning land and his widow outlived him, search for his heirs' conveyances after her death as well as after his. What she held as dower went back into his estate for his heirs. The estate should then have been reopened, but often the only record of the division is in the deed books, sometimes only in deeds for the separate pieces sold out of the family years later [S48]. Such a deed may not mention the widow or her death [S47].

- **Dower after remarriage or relocation.** If a historical power of attorney mentions dower in a deceased husband’s tract, read it alongside the deed’s intestacy recital. Record the dower his widow claims and the inherited interest the deed attributes to the child separately [S211], [S213]. Keep dower in the title search after remarriage or relocation. Check the law in force and look for an assignment or release before dating the end of her interest [S211], [S213].

- **Division directed by a will.** Copy the event that triggers the division and any boundary calls for the dividing line from the devise [S179]. Record the prescribed direction and any clause allowing the devisees to agree to divide the land differently [S217]. Record any right of first choice alongside the stated shares [S179], [S180]. Check later partition records or deeds before assigning a particular parcel to a devisee.

- **A widow’s will over a life estate.** Check her husband’s deed or will for the duration of her interest and the named remaindermen. If the estate was measured by her life, her interest ended at death, even though she could convey that interest while alive [S52]. In one reported case a widow’s will left her property to one son, but the farm was already settled on the children after her death [S51]. Check the probate decision and the remaindermen’s deeds before recording who acquired the farm.

- **Land outside the probate county.** Search the deed indexes where the land lay, including decades after death [S50]. A mid-1940s Nebraska title record identified an Illinois will made relevant by an owner’s death in the 1890s [S49]. Follow any named estate or will back to its jurisdiction.

- **Family division agreement.** When no will resolves which of two same-named landholders was the parent, look in the land books for an agreement or partition deed dividing either candidate’s tract, according to Jacobus’s advice [S104†]. Match the land to the earlier owner, then copy each stated relationship and the share allotted. Seek corroboration for any relationship inferred from the division [S105].

- **Resale of partitioned land.** Pair each allotted parcel or share with every named recipient, including those with a different surname [S238]. Use the allotment and the names of the other recipients to find a later sale, as in the case reported by Russell in the available excerpt [S237†]. Compare the parcel description and any recital of the allotment before assigning the sale to the person you seek [S239]. Copy the seller’s stated residence with the sale date [S240].

- **A gift deed cited in a later notice.** When the deed itself is missing, search historical notices for the parties and holding. For early nineteenth-century Finland, include *Finlands Allmänna Tidning* [S113], [S114]. Log the notice date and the deed date separately, with the stated recipients and the share conveyed. Follow the reference to the deed to check those details.

## 4. Read party descriptions literally

- **Wife's or widow's release.** Check the release for her maiden name. List her witnesses as possible relatives to test. The presenter says the release may give the maiden name and may be witnessed by her family [S2]. Witness kinship stays unproven until another record supports it.
- **"Of [place]."** Record it exactly as written, including relative forms such as "of the same place." Treat it as a place tied to the party on the instrument date, usually residence. Do not use it to confirm or overturn a birthplace without a source that states birth [S8].
- **Security for a court bond.** If a deed or deed of trust says it protects a surety on a named court bond, read the recital explaining that purpose, not only the opening parties. Preserve any stated relationship separately from the deed maker, surety, trustee and person bound to appear. Use the supplied names, court, term and dates to queue the corresponding bond or case, then check the cross-reference on the retrieved records. Providing security or acting as surety alone establishes no kinship. [S10]
- **Candidate pool from same-surname parties.** When the parents are unknown, sweep county land records for every party with the surname, starting about 20 years before the target's birth. Then follow each candidate child's own deeds back to their grantors, and note witnesses who recur [S5]. Treat the pool as candidates. Land records seldom name children [S5].
- **Search window.** A deed may not have been recorded until many years after the transaction. The presenter says filing was not required at the time. Search at least 20 years past the ancestor's last known date in the area [S1]. Record the instrument date and the recording date separately, as the land-record recipe requires.

- **Surnames joined by “otherwise.”** When a historical will joins two surnames with “otherwise” in a single person’s description, record both under that person [S211], [S214]. Use both forms to search for her heirs in later deeds [S211]. Leave which was a birth or married surname open unless the records establish it [S214].

- **A name introduced by *née*.** In a historical deed, record the maiden name introduced by *née* alongside the name under which the grantor conveyed the land [S250], [S251]. Look for an independent record linking the two names.

- **A grantor’s former name.** When a historical power of attorney gives the grantor’s new name followed by “late” and her earlier name, record the earlier form as a former name and search under both [S211], [S215]. Use the name after “widow and relict of” to identify her deceased husband as stated in the instrument [S211].

- **“My trusty friend.”** When a historical power of attorney uses this phrase in the appointment, record the appointee as attorney-in-fact [S216]. Check the related deed’s spousal and parentage wording to test whether the agent was also an in-law [S211]. Leave kinship open if the appointment is the only evidence.

- **Who appeared when the deed was proved.** Read the proof or acknowledgment endorsement and check the matching court minutes if the endorsement is unclear [S172], [S173]. Record who swore or acknowledged the deed and where and when that happened. For each appearance, distinguish testimony to the grantor’s execution from testimony identifying another witness’s handwriting [S27], [S178]. Keep each appearance separate from execution and registration. If the entry gives only a witness’s oath, leave the grantor’s presence at the court session unresolved [S172], [S173].

- **Residence in an acknowledgment or proof.** Read every endorsement after the signatures in a historical deed. Copy any residence the endorsement states for each party, with its date and qualifiers [S276], [S277]. Record the place of appearance separately. Use the stated residence to select historical census or tax records for corroboration. Leave residence open when the endorsement gives only the officer’s location.

- **County clues in a North Carolina deed of gift.** Record the donor’s stated county from the deed and the registration county from the clerk’s endorsement separately. Use the first to look for records of the donor and the second to locate the recorded deed. If the deed gives no destination for the enslaved person, leave it open until dated evidence establishes where that person went. The source description is based on the available excerpt. [S313]

- **Two women on a colonial North Carolina sale deed.** When a 1768 deed carries two women’s signatures, read the private examination and formal dower release alongside the signatures [S223], [S224]. According to Russell’s advice in the available excerpt, if the seller inherited from his father under primogeniture, favor the examined woman as his wife and test the other signer as his widowed mother [S222†]. Check the descent under the law at the father’s death [S226]. If the mother was assigned dower in the tract, read the son’s fee-simple interest subject to her life estate [S225]. Check the granting and release clauses to see whether their joint deed disposed of both interests. Keep both identities provisional if supported only by signature order.

- **Same-given-name wives.** Check whom the deed or acknowledgment identifies as the husband of the woman releasing dower [S162]. If a proposed match would give her two husbands, check whether the other husband was alive and that marriage was still in force on the deed date. An overlap supported by independent records can rule out the match [S161].

- **A wife’s given name in a namesake search.** When a historical Pennsylvania sale deed could belong to either of two men, read the party descriptions and any spousal release for the wife’s given name [S198]. Compare it with the wife independently documented for the target on the deed’s execution date [S197]. Check a mismatch for a name variant or an intervening marriage. If the evidence identifies the other man, file the deed with his transactions and continue through the index. Keep the deed unassigned while the conflict is unresolved.

- **A spouse missing in a namesake search.** When a historical sale deed omits the spouse you would expect for a candidate, compare similar conveyances from the same place and period for how spouses joined [S250]. Check whether the candidate was married at execution and whether the law in force required spousal consent for that kind of property [S253]. Weigh the omission alongside the parties’ stated residences and other dated identity evidence [S250]. Leave identity and marital status open on the omission alone.

- **Wife’s signature missing from one deed.** Compare the grantor’s earlier and later deeds by execution date for the wife’s name before inferring death and remarriage [S181]. If a hand-copied entry lacks her signature, check the signed original for an omission [S182]. Test temporary absence, including refuge during a conflict, with records that place her elsewhere at execution [S181].

- **Wife’s signature across different instruments.** If the wife is named as such and signed a historical sale deed, copy her name and stated role and log the execution date as evidence she was alive [S192]. If a later Virginia Land Office assignment omits her, identify what the assignment transfers [S192], [S193]. Check the law in force then for any interest she would have had to release in that instrument [S194]. Leave her survival at the later date open while the signing requirement is unresolved [S192].

- **Marriage evidence for a proposed mother.** Date the stated spousal relationship to the deed’s execution. Compare that date with the child’s estimated birth range [S163]. If the deed postdates the range, look for an earlier record tying the couple together or evidence naming the child’s mother. Keep maternity open when the deed supplies the only link [S163].

- **Buyer named as the wife’s father in family tradition.** If a couple’s historical sale deed supplies the buyer’s name, check whether the tradition grew out of that sale [S192]. Compare the deed sequences of same-named buyers before choosing whose estate to examine. Seek evidence of their relationship independent of the sale and the tradition before assigning parentage [S192].

- **Widowhood in a land grant.** When a historical grant identifies the grantee as a named man’s widow, verify that he is the husband you are tracing and use the grant’s date as the latest bound for his death [S138]. If his will survives, use its execution date as the earliest bound and search the interval for a death, burial or probate record [S137]. A grant naming her only as his wife supplies no widowhood date.

- **Senior, Junior or Second.** Build a separate deed sequence for each same-named candidate and compare tract names, source-of-title recitals and stated relationships before assigning a father [S106]. In a Fairfield example reported by Jacobus, the land records identified the man styled Senior as the earlier namesake’s son [S104†]. Treat each suffix as a label on that record’s date.

- **A party recorded only by initials.** Copy the initials exactly from the historical deed [S252]. Keep the given names open even when a candidate’s full name fits the initials. Compare the candidate’s dated residence and other transactions before assigning the deed [S250].

- **An initialed grantee in a gift deed.** If a deed made for love and affection gives only a grantee’s initial, test it against the given names of children identified by a deponent in a later chancery case [S291]. If the initial was previously matched to another candidate’s middle name, check what independently ties each candidate to the grantor before assigning the deed [S291].

- **Several deeds recorded together.** Search adjacent entries for the same grantee. Recording order follows delivery to the recorder, and deeds signed years apart could be filed together [S66]. Extend the search through a later sale or inheritance and record execution and recording dates separately [S67].

- **A gap that raises a backdating question.** In a historical deed, read the dated attestation and acknowledgment on the signed original when available. Distinguish a witness’s statement about seeing the signature from an officer’s record of acknowledgment [S154], [S157]. Compare the wording and dates with other originals from the same locality and period to test what was customary [S154]. A recording delay alone leaves backdating unresolved.

- **Separate the tract’s county from the parties’ residences.** Search the deed where the land lay, then use each party’s stated residence to find census, tax and court records [S28]. An 1815 Ohio buyer was described as “of Knox Co”; the tract lay in what became Holmes County only in 1824 [S29], [S30]. Date both jurisdictions. Successive Arkansas patents named Izard and then Fulton, formed from Izard effective 1 January 1843 [S31], [S32]. Check which side of the new boundary the residence occupied before inferring a move.

- **Resident named in someone else's deed.** According to the presenter, read the landowner's historical deeds for clauses naming the person you seek as a resident [S87†]. Record the wording and parcel as a residence clue dated to the deed or to the period the clause states [S88]. Require title evidence before assigning ownership to the resident.

- **A proprietor named in print.** When a historical newspaper calls someone the proprietor, compare the label with the establishment’s dated stationery and the property’s title chain. Record who took title to the premises and whom the business identified as proprietor on each date [S154], [S158].

- **Buyer’s residence on the tract.** Test whether the buyer lived on the tract, as Michael John Neill suggests in the search-result excerpt [S131†]. Use the deed to date the purchase. Match the tract to a dated census or other record that places the buyer there before recording residence [S132].

- **Patents in more than one county.** According to the *Research Like a Pro* excerpt, check a historical patentee’s holdings in other counties before weighing a shared county as a kinship clue [S189†], [S190]. If the holdings span several counties, consider land speculation as a possible explanation [S191]. Compare patent dates and tract locations with dated census entries and newspaper notices that place the people in the area. Keep kinship open on a county match alone [S190].

- **Widow’s purchase of the house she occupies.** If the historical purchase deed describes the house as her residence, record the clause as evidence that she lived there by the deed’s execution date [S179]. Trace the purchased lot separately from her late husband’s land until the boundary descriptions and title records show how the parcels relate [S179].

- **Age of a buyer or lessee.** Do not conclude from a land purchase or lease alone that the party had reached 21, because an infant's contract to purchase land and a lease to an infant were voidable, not void [S23], [S24]. The Legal Genealogist applies this to land deeds where a jurisdiction treats minors' non-necessary contracts as voidable and says land generally was not a necessary [S25].

- **How the seller acquired the land.** Extract the source of title from the parcel description, including any stated relationship to an earlier owner [S26]. Tennessee deeds named a grantor’s father, yet several men in the county bore the father’s name [S27]. Trace the earlier conveyance and distinguish the candidates before assigning him.

- **Danish probate extract in the title chain.** In a historical Danish deed or register entry, read *hjemmel* as the basis of title. When a widow’s *hjemmel* is given as a *skifteudskrift*, follow the reference to the probate extract and enter it in the chain alongside her later conveyance. Check the extract for the widow’s stated interest and the property it covers [S96]. When the deed cites a dated *skifte* as the basis of title, enter the recited probate date separately from the deed and its registration [S96]. If the deed gives no earlier conveyance, use the probate date to narrow the [Danish probate search](danish-church-book-probate-recovery.md) under the authority for the place, period and deceased person’s status [S281].

- **Maryland prior-deed recital.** The presenter reports finding earlier title information in Maryland deeds [S107†]. Find the “being the same” wording or its equivalent, follow the cited book and page, and check that the parcel matches. If the reference is absent, search the seller as grantee in the earlier index [S108].

- **Planter in colonial southern Maryland.** Copy *planter* as written. In late-seventeenth-century southern Maryland, read it as an occupation centered on growing tobacco [S174], [S175]. Use separate evidence to establish the farm’s size or whether the person enslaved anyone.

- **Plantation in Virginia estate and land records.** If a will describes a tract as a *plantation*, record the term as the tract description and leave enslavement unresolved on that label alone [S204]. Check the household’s dated personal property tax entries or estate papers for evidence [S206].

- **Qualified relationships in a land report.** When a committee recites a conveyance, keep qualifiers such as “reputed” and “as it is said” attached to the specific claims about descent, heirship or marriage [S174]. Record the committee’s assessment that the deeds appeared duly executed as a separate statement [S174]. Corroborate each qualified relationship independently.

- **Wife’s inherited interest.** When a marriage record is missing, examine early Connecticut deeds in which husband and wife convey together. Look for land set to her from her father's estate in the source-of-title wording, according to Jacobus’s advice [S89†]. Copy the estate recital and compare the woman, spouse and parcel with the estate distribution before assigning her a father. In an 1869 Connecticut deed that recites an allotment, the woman’s co-grantor has a different given name from the husband named for the distributee [S90].

- **An in-law named in a land instrument.** If a historical land instrument describes a party as someone’s son-in-law, look for the party and spouse in a census taken before the instrument. Compare the named in-law’s surname as written with the spouse’s surname in the couple’s entry and with surnames in other households in the same return [S134], [S135], [S136]. Treat a matching household as a lead to the spouse’s birth family. Seek separate evidence linking the spouse to the proposed parent before assigning parentage.

- **Court proof of a deed your target witnessed.** Read the later testimony even if the target never owned the land. In one Tennessee proof, the men identifying an absent witness’s handwriting called themselves his father and brother [S27]. Record exactly who claimed which relationship. Another signatory’s matching surname or “Jr.”, or the absence of a son from one candidate’s known family, still needs independent support.

- **An absent witness’s reported residence.** If a historical deed proof places an absent witness outside the state, carry the statement forward as a residence lead with the speaker and testimony date [S27], [S178]. Preserve any qualifier such as “last account” and seek dated residence evidence before assigning a destination or dating the move [S27].

- **Marriage settlement.** Read any separate-estate provisions, trustee appointments and witness signatures. A simple settlement could have no trustee, and a relative could serve where one was appointed [S34]. Record every trustee and witness as a possible relative. Test their identities, including a woman’s married name, in independent records before assigning the relationship [S33].

- **Separate marriage contributions from another party’s payments.** In an account of a colonial Chilean marriage, record each item and amount with its named contributor and the clause that describes it. In Cofré’s *Los Jerez*, Domingo Jerez Silva’s *arras* entry lists livestock and then describes payments his father made on his behalf [S307]. The wine intended for buying goats appears under Nicolás Jerez Silva [S307]. Keep the two men’s entries separate and use the underlying instruments to establish which payments formed part of each marriage contribution.

- **Names in boundary descriptions.** Extract every adjoining owner, including women under a new married surname [S54]. A 1780 Massachusetts deed named the seller’s remarried mother in its boundaries without calling her his mother [S53]. Test each proposed relationship outside the deed.

- **Grant recipient.** Read the issued patent’s granting clause before crediting a historical land grant to a person found in the grant file [S139]. Record an appearance solely as a surveyor, chain carrier or adjoiner as a dated association with the tract. Require a grant naming the person as a grantee before entering an acquisition by grant [S137], [S139].

- **A grantee acting for another.** When early settlement papers suggest a purchase was made for someone else, match the entries to the deed by tract and date [S285]. Record the named grantee, the stated source of the payment and whom each record says the purchase was for. If the deed gives no trust terms, check for a separate declaration or court finding for that tract before entering a beneficiary in the title chain [S285]. According to the supplied interview excerpt, Sankovitch describes intermediaries acquiring land for the Universal Friends settlement [S284†].

- **Deed witnesses.** Do not assign one witness to the husband's family and one to the wife's, as a guidebook did [S55]. Colonial law asked only that a witness be credible, meaning competent to testify and without an interest in the transaction; Virginia's 1710 act, for example, required deeds for land to be proved by two or more credible witnesses [S56]. Treat each witness as an associate lead. Research first the witnesses who recur on documents the person signed, especially across years and places [S55], [S57].

- **The grantor of a deed your target witnessed.** When the person you are tracing signed a historical deed as a witness, take the grantor’s name from the granting clause and follow that person as an associate lead, according to Dyer’s advice in the episode transcript [S274†], [S275]. Check whether an official duty explains the witness’s appearance and require separate evidence before assigning kinship [S103].

- **Official roles of witnesses.** Before prioritizing a witness as a relative or household lead, check whether a justice or clerk who drew the deed also witnessed it, according to Jacobus’s advice on early Connecticut deeds [S89†]. Compare the witness, acknowledgment and recording lines and record each role stated. A 1711 Preston deed lists the same man as witness and acknowledging justice [S92]. Compare appearances on deeds for other grantors and seek a separate family or household link before prioritizing a recurring official signature.

- **Chain carriers.** Read a name marked CC, CB or SCC on a survey, plat or grant as a chain carrier, who carried the surveyor's measuring chain, not as a witness or a party [S58], [S59]. Do not infer legal age from a plain CC: a Tennessee land glossary reads C.C. as possibly under legal age and S.C.C., a sworn carrier, as having reached it [S82], and a Cumberland County, North Carolina, page gives 14 as the minimum age for male carriers [S83]. Family members commonly carried the chain [S60], [S82]; the man having the survey made very often had relatives carry it, especially brothers-in-law, but carriers could be anyone [S61]. List them as possible kin of the landowner to test.

- **Chain carriers across related surveys.** Compare recurring carriers with the landholder’s established birth surname and the named adjoining owners. Follow a surname match as a kinship lead and check whether an adjoining tract explains the carrier’s involvement [S169].

- **Mortgage lenders.** Identify the lender or note holder in every mortgage and trust deed, including private lenders in a long series [S50], [S63]. An 1879 trust deed named a wife’s mother and stepfather as lenders without stating their kinship [S62]. Record the parties and obligation as written and seek independent evidence of the relationship.

- **Separation recited in a deed.** When a spouse remarried, search deed books where the couple lived for property divisions and separation agreements. A Kentucky deed divided a couple’s property while expressly saying they were still married [S64]. The agreement may also name a parent from whom property came [S65]. Use the date by which separation is documented unless the deed gives the separation date itself. Seek a separate record for divorce or death.

- **Mortgages after divorce.** To test whether deceased former spouses still had dealings over property, check historical mortgages for both names on the same instrument, using the example reported by Michael John Neill as a lead [S120†], [S121]. Compare the mortgage’s execution date with the divorce decree and record each person’s stated role [S122]. Require separate evidence of remarriage or a shared household.

- **Danish mortgages and rights of way.** In a historical family conveyance, follow the parcel’s references to related *panteobligationer* and *deklarationer*. Copy creditor and right-of-way beneficiary as roles and record each stated relationship with the instrument that supplies it [S96], [S97]. A right of way identifies a beneficiary, whose relationship to the grantor needs its own evidence.

- **A predecessor’s departure from a Danish farm.** In Hørdum’s abstracts, distinguish a predecessor who died (*fradøde*), surrendered the tenancy (*afstod*) or moved away (*fraflyttet*) [S296]. Copy any stated reason, relative timing and relationship. The Hinnerup entry calling the predecessor a neighbour says he moved away amid poverty and arrears; leave death and kinship open [S296]. Establish the reference date of any relative death interval before searching for a burial.

- **Notarial purchases prompted by a gravestone.** For a historical inscription naming a donor or parent from the Białystok, Bielsk or Sokółka district, use the locality, name and approximate date to check the purchase approvals in *Starszy Notariusz Sądu Okręgowego w Grodnie*, fonds 4/280/0 [S112]. Compare any stated occupation, locality and name forms across stone and record, preserving the original spellings. Copy any named father from the purchase, and verify the link in the approval or its enclosures before extending the lineage [S111], [S112].

## 5. Decide parcel identity before linking deeds

To test whether two deeds or mortgages concern the same land, compare:

- boundary calls and shape;
- book-and-page citations of earlier deeds;
- acreage or dimensions;
- adjoining owners named.

**Named adjoiners without measured calls.** If the deeds give adjoining owners without bearings or distances, compare the owners named for the proposed parent’s land with those in each namesake’s deeds [S264]. Check the neighbors’ own dated deeds to see whether the names refer to the same adjoining holdings [S264], [S265]. Use the overlap to test which candidate held land nearby and keep parcel boundaries and parentage open on that evidence alone.

**Numbered town lots.** When comparing a historical mortgage release with a tax entry, match the plat or subdivision, block and lot [S227], [S230]. Keep lots with the same number in different blocks on the same plat separate. Locate both lots on the period plat to check whether they adjoin [S227], [S230].

**Street address from a town lot.** When a historical deed gives a lot and a street, match both to the same parcel on the town plat, according to Dyer’s account in the available excerpt [S243†]. If the plat only places the lot on the street, check a dated fire insurance map for a street number tied to the parcel [S244]. Check the map key and leave the street number open if the map gives only lot or survey numbers [S244].

**Mortgage associated with a purchase.** Look for a mortgage tied to the purchase, as Michael John Neill suggests in the search-result excerpt [S131†]. Search under the historical purchaser’s name around the deed’s execution date and check for a deed of trust as well [S122]. Match the legal description, dates and parties, then read the debt recital for a link to the purchase [S133]. Leave the financing question open when the instruments establish only that the same property secured a debt.

**Messuage.** Read *messuage* as a dwelling property that can include outbuildings and associated land [S126], [S127]. Use the deed’s boundaries and separately described parcels to establish its extent [S127], [S128].

**Mansion in a parcel description.** When a nineteenth-century American deed or estate record describes a *mansion*, check the surrounding parcel description for the property’s main dwelling [S269], [S271]. Require a description or measurements of the building before recording its size.

**Buildings described as improvements.** In historical North Carolina land records, read *improvements* as a term that can include buildings [S278], [S279]. When following a sale or inheritance, use the deed or estate papers to record which identified buildings went with each tract. Leave particular buildings unidentified when the record gives only the collective term.

Record a smaller parcel as part of a larger tract only where boundaries and conveyances support the link. In an AI-assisted comparison, the same original date and grantor appeared in a deed concerning a different lot [S9]. Compare dimensions, adjoining owners and the cited book and page on the images.

**Dwelling on part of a tract.** If the parcel description says the grantee already lives on the part conveyed, record that part as the grantee’s stated residence at execution [S217]. Use the adjoining tract named in the clause to narrow the dwelling search within the parent tract. Keep the house site approximate until the boundary calls or other records locate it [S217].

**Land excepted from the conveyance.** Read the acreage and boundary calls with the exception clause [S205], [S208]. Carry the exception into the parcel record. If the deed excepts land laid out for a town, compare the clause with the cited act and any surviving plat to locate the excluded land [S208], [S210]. Keep its precise extent open if the boundary cannot be placed.

**Acreage from nested quarter sections.** For a standard Public Land Survey System section, start with 640 nominal acres. Divide by four for each quarter, starting with the quarter nearest the section number [S254], [S255]. Then subtract any acreage the description expressly excludes from that subdivision. Record the result as calculated acreage and preserve any stated acreage separately [S254]. Use the survey plat for acreage in numbered lots or irregular subdivisions [S255].

Record the fractional interest actually conveyed and trace the owners of the remaining shares, including descendants of a deceased co-heir. A North Carolina deed for two brothers’ shares left a third share unaccounted for by that conveyance [S22]. Search for a separate transfer before recording ownership of the whole tract.

**A proposed reunion of a divided tract.** When a devise and a deed recital seem to bring a divided tract into one household, compare each with the tract names and estate terms in the later land proceeding [S174], [S176], [S177]. Record the devisee and grantee separately, including any interest described as held in right of a spouse. Enter a reunion only when both title chains place the parts of the original tract under the same ownership at the same time.

**Transfer appended to an earlier contract.** When following a share into the next generation, read through the earlier purchase for a dated appendix. Record the appended transfer under its own date and compare it with any separate division of the same date. Identify whose share passes. If a wife is transferring her own share and the instrument is silent on her husband’s status, leave his survival open [S164].

**Farm shares and exceptions.** In a historical Finnish gift deed, record the farm identifier, fractional share and any stated *manttaali* figure in separate fields. Extract exceptions from the movable-property clause separately so those items stay out of the transfer inventory [S99].

**Subdivided Danish farms.** Record the cadastral number and the part of each parcel conveyed. Match the deed descriptions to a period cadastral map or register, identify the parcel that held the farm buildings, and follow that parcel through later deeds when tracing the farmstead. Keep a separate chain for the other parcels [S96], [S97].

**A Danish tenant’s purchase of the farm.** Follow the farm’s deeds backward to the estate owner’s conveyance to the tenant [S96], [S282]. If the deed leaves the buyer’s earlier role unclear, match the buyer and farm to an earlier tenancy agreement (*fæstebrev*) [S283]. Date the documented change from tenancy to ownership from the conveyance and keep the earlier tenancy dates with their own records.

For each parcel, tabulate acreage acquired, disposed of and still held [S68]. Reconcile differences against the legal descriptions and allow for survey variation. Check probate [S71] and transactions outside the years searched [S69]. When full-text search returns unequal acreages, compare the tracts before assuming a missing deed, then search the grantor and grantee indexes by hand [S70]. Inspect the images for transcription errors [S72].

**Part of a named grant conveyed.** Match the deed’s description to the issued grant. If the acreages are comparable, subtract the acreage of each documented, nonoverlapping part conveyed from the original grant acreage [S272]. Enter the balance as estimated acreage still to account for. Trace its disposition separately before closing the original tract’s title chain [S273].

**A colonial Chilean grant and its act of possession.** Compare the area in the *merced* with each allotment described in the matching *toma de posesión*, retaining the original units and landmarks [S298], [S299]. In the 1610 Cáhuil example, keep the separately described lagoon parcels distinct and record the 150 *cuadras* at the bay as a stated upper limit [S298], [S299]. Plot each piece its landmarks support and leave the rest open until boundary evidence locates it.

**Trace originals and copies of earlier titles separately.** When an exchange identifies who received copies of earlier titles and who retained the originals, record each title and its recipient by version. Cristián Cofré León’s transcription of the 10 December 1638 Santiago exchange names Antonio de Lesana as recipient of a *traslado* of each title and Lorenzo Núñez de Silva as the person who kept the originals. Follow the citation to Archivo Nacional Histórico, Real Audiencia, volume 2128, pieza 3, folio 65. Use the named titles and holder as leads to the originals and date later custody from its own evidence [S299].

**Acreage missing from an inheritance division.** Follow the share into a later sale, as reported in Carter’s interview [S263†], [S264]. Use the sale’s acreage to estimate the earlier share only after matching the tract and checking for intervening splits or additions [S264], [S265]. If the division assigns one heir the residue, total the nonoverlapping acreage held at the division and subtract all the other documented allotments [S264]. Add the heir’s separate purchases when reconstructing their later holdings and account for any intervening disposals. Label reconstructed acreages as estimates. Leave the residue unresolved if the original holdings or other allotments are incomplete.

**Earlier devise and later deed to the same person.** Tabulate the acreage and calls from the grantor’s earlier devise and later deed alongside what the grantee’s own will disposes of [S217], [S180]. Test whether the deed covers the same land, overlaps it or adds a separate parcel, and compare the acreage each reading explains. Enter the acreage in the grantee’s will as the land the testator claimed to dispose of. Leave any unexplained acreage and its acquisition unresolved [S217].

**Purchase recited in a will.** When the acquisition deed for a lot in colonial Concord, Massachusetts, is missing, copy the seller and tract from any purchase the testator recites in the devise [S231]. Use both parties and the lot description to look for the matching deed [S233]. Check the town’s land divisions for the original allotment and leave the first allottee open if the town entry only lists who held the lot later [S232].

**Parent’s purchase recited in an heir’s will.** Search for the recited seller as grantor and the parent as grantee [S264]. Compare the acquisition deed with both generations’ devises. Check which part of the purchase passed at each transfer before carrying the original acreage forward [S264], [S265].

**A devise across tract boundaries.** Follow the will’s boundary calls through each tract the lines enter before assigning acreage. If the will gives one acreage for the combined remnants of several tracts, enter it once for the combined remainder. Leave the acreage of each constituent part open until the calls or later records support a split [S217], [S180].

**Earlier transaction missing from the index.** In a Scots-Irish title search, read later deeds and memorials for recitals of the missing transaction [S100], [S101]. Copy the earlier parties, date and tract as recited and retain the later instrument’s locator. Keep searching for the earlier instrument or another contemporary account before calling it unrecorded.

**Seller’s acquisition missing.** Work back by tract through earlier generations and test inheritance through the seller’s wife, according to the presenter’s advice [S102†]. Read the adjoining owners’ deeds in date order and compare whom they name along the shared boundary [S103]. Treat a changed name there as a lead to a transfer or the wife’s birth surname and test it against conveyances and estate records.

**An address described as someone’s house.** For a historical Turku plot, use its plot number in the topographical section of Dahlström’s cards [S116]. Compare sale and mortgage entries for each share, follow their references to the underlying records, and test purchase, inheritance and reacquisition of a previously sold share. In Kyläkoski’s account, newspaper notices began calling the same place the son’s house, but the card showed that he bought his share from his stepfather [S115].

When a gift deed might resolve a disputed branch assignment in a published genealogy, trace the same parcel from the purchase through the gift and any later conveyances [S84], [S86]. Compare the owners named in that chain with the people each proposed branch places on the tract. Record any missing transfer and corroborate the proposed relationships with other records.

**Susquehanna Company lot claims.** For a Wyoming Valley lot, find the claimant in Donna Bingham Munger’s *Connecticut’s Pennsylvania “Colony”*, vol. III, *The Claimants*. Match the township and lot number, and record the drawer and the references for the title chain [S94]. Read the chain for stated family relationships, a clue reported in the presenter’s discussion of claimants descended from original proprietors [S93†], [S94]. Check each relationship against the cited deeds or estate papers. If the chain leaves a transfer unresolved, search *Seventeen Townships: Claimant Papers* (Pennsylvania Land Office, RG 17, series 17.197) by township and claimant surname [S95]. Test purchase and inheritance before inferring a family link from successive ownership.

Keep similar surnames such as Wilmer and Wimmer separate until the parties and parcels can be matched. Where a later deed cites a different day, compare the earlier deed’s body, acknowledgment and cover note on the images. A proposed 13th/30th misreading in an AI-assisted comparison remained unverified by its presenter [S9]. Preserve both readings pending inspection.

To locate a metes-and-bounds tract, combine the calls from its grants, surveys and deeds with adjoining owners’ descriptions that name the same corners [S35]. Fit the roads, watercourses, ridges and neighbours together, then anchor the assembled plats to an identifiable feature on a period map before comparing a modern map [S36]. If only survey transcriptions survive in the material searched, report an approximate location and seek original plats in the county surveyor’s books [S35].

**A creek in a grant and later deeds.** If a corner tree can no longer be located, start with the named watercourse repeated in the grant and later deeds to place candidate subdivisions, according to Elder’s advice in the episode transcript [S292†], [S293]. Keep the tree call in the comparison and match the other calls and any prior-survey references before assigning a subdivision to the grant [S294].

**Record presentation of an earlier deed as its own act.** Copy the presenter and presentation date, then record the earlier instrument’s date as recited. Kirstin Nørgaard-Pedersen’s Dronningborg extract, entry 28, says Jens Andersen of Mollerup presented a deed on 23 December 1660 and gives the deed date as “28/x 1632” [S308]. Keep that reading and require explicit wording before recording a new conveyance, proof or registration on the presentation date.

**Compare the purchase writing with the later conveyance.** In a historical Danish court entry, give the purchase writing, its presentation and the conveyance their own date and party fields. In Bjarne Nørgaard-Pedersen’s Randers extract under 19 January 1685, Hans Pedersen presents a purchase writing naming Johan Steenbeck and two Grønborg stalls. The extract then describes the conveyance of the same stalls to Hans [S309]. Use the repeated description to link the stages and check the full entry and instruments for the grantor’s identity and authority and any date the extract leaves open.

**Search the parties named at each stage.** When a historical Danish court entry recites a sale and then records a conveyance, extract the actors and property for each clause. Search under the names from both clauses. In Bjarne Nørgaard-Pedersen’s opening 1581 Viborg Landsting extract, Mette Mortensdatter and Jens Tomasen are both named in the sale of Store and Lille Milsted to Jesper Vognsen. In the later conveyance clause, Mette alone is named as conveying the same property to him [S310]. Check the original entry for the date of the sale and the capacity in which Mette acted.

**Pair Danish title instruments by their reference and terms.** In Kirstin Nørgaard-Pedersen’s Skanderborg title extract, Sjelle entries 72 and 73 both concern a half-farm numbered 8. In entry 72, the court deed of 20 November 1695 refers to the purchase writing of 28 October 1695. In entry 73, compare the 13 March 1714 purchase writing and 11 April 1714 court deed through Niels Pedersen and the reference to Anders Jensen’s former half-farm [S311]. Use the instrument reference, parties and property together to pair the records. Check the originals or full copies for the exact share and grantee when the extract leaves them unclear.

**Survey recited in a deed.** Record the named surveyor [S208], [S209]. Enter the recited survey date separately from the deed’s execution date [S208]. Use the recited details to look for the survey and compare its calls with the deed before attaching it to the parcel.

**An adjoining owner named in a later grant.** For a Northern Neck grant, record the survey, grant and any delivery dates separately [S218], [S219]. Compare the survey’s boundary call with the grant and match the adjoining tract to the named owner’s dated conveyance [S218], [S220]. If the call preserves an earlier owner, require separate dated evidence to place that person on the tract when the grant issued or was delivered.

**A lease and an adjoining master’s tract.** When testing parentage in colonial Virginia, match the master named in a service indenture to the tract adjoining the leased land. Compare the indenture date and any documented birth date with the lease’s stated term [S241]. Trace assignments and seek dated records that place the relevant people on each tract around those events [S242]. Overlap with the stated term alone leaves proximity and parentage open.

**A tract named in a will.** When a historical will gives a tract’s acreage and road, use both to screen later sales by a child named in the will, as reported in the publisher’s episode transcript [S186†], [S187]. Read the sale deed for a named creek or other watercourse. Compare that call and the road with other deed descriptions and period maps [S187], [S188]. Keep same-named testators separate until the land descriptions and title evidence tie the sale to the devised tract.

**Holdings in the same survey township.** When several historical county deeds use the same principal meridian, township and range, plot their sections and subdivisions together on graph paper [S184], [S185]. Label each outline with its deed and date. Use gaps between the plots to flag separate groups of parcels for title tracing [S184].

**Deeds and patents in the same county.** When a shared county suggests a connection, compare the legal descriptions in one person’s deeds with the tracts patented by the other [S288], [S145]. For any overlap, trace the intervening conveyances before recording a transfer between them [S146]. If the tracts differ, record the result for the tracts compared and leave kinship open.

**Separately described land in one riverside contract.** Plot the tract and any separately bounded share against their own landmarks. Keep a second tract open, including on the opposite bank, until the calls and the map justify joining the descriptions [S164].

**Aboiteau in a boundary call.** In an Acadian land contract, record what the *aboiteau* did to the named stream according to the clause [S164]. Compare historical maps with the stream and any candidate sluice or embankment remains. Establish the feature’s date and connection to the contract before fixing a boundary there [S165].

**An early settler on the same numbered lot.** Use a town history to identify possible earlier occupants, according to the available transcript and slides from Greenhalgh and Taylor [S302†], [S303]. Check the township and which part of the original lot the deed covers. In the New Berlin example, the deed in the slides concerns part of lot 76, and a published town-history transcription discusses early settlers across lots 76 and 77 [S303], [S306]. Keep the earlier holder’s exact parcel open until a deed or plat identifies it. If the names match, check intervening conveyances and estate papers before inferring inheritance or kinship.

**Similar place names.** According to the *Research Like a Pro* excerpt, check whether similar creek names in the deeds of namesakes label separate streams on a county map [S144†]. Trace each candidate’s course to its junction with a named waterway before matching the creek calls [S147], [S148]. Where two historical cemeteries have the same name, locate the deeded tract by its district, riverbank and adjoining boundaries before linking it to either cemetery. Keep a party’s later burial location separate from the tract identification [S149].

**Adjoining owners omitted from the calls.** According to the *Research Like a Pro* excerpt, plot the tract and identify owners of the surrounding parcels when the deed leaves them unnamed [S144†], [S150], [S151]. Compare those owners with dated records from the proposed earlier county or state to test the migration lead [S151].

**Common fence in a boundary dispute.** Read the finding for the people responsible for the shared fence and keep the livestock owner’s role separate. Use the shared obligation as a lead to neighbouring holdings and compare the deed boundaries before assigning the fence line to a particular tract [S164], [S168].

**The grantee’s own line.** When a historical grant says it adjoins the grantee’s “own line”, copy the call and look for the adjoining tract in earlier deeds as well as grants [S152], [S153]. Match the shared boundary before attributing the tract to any particular conveyance or inheritance [S152].

**A corner outside the owner’s known patent.** When a later survey names a familiar owner at a corner that the known patent cannot explain, check the owner’s will for another tract and look for its acquisition deed [S204]. Use the survey calls and the dated deed to test the second tract at that corner. A map labelled by original patentees needs the intervening conveyances before it can identify a later adjoining owner [S207].

**Given-name variants in related surveys.** Copy each form as written. Where two forms could name one landholder, match the surveys’ calls to the same earlier tract or corner. Use that match with dated title or residence evidence to test the identification [S169].

**Homestead on a watercourse.** Compare grants and later conveyances for candidate tracts on both banks [S137]. If a tract stayed in another family’s title chain, keep it in the residence search and look for a historical lease naming the occupant and tract [S137], [S142]. If the first known grant postdates the proposed occupation, check earlier surveys and records of disputed land claims for dated statements of residence or improvements [S143]. Record the earliest supported occupation separately from the grant date [S137], [S143].

**Existing features in a church deed.** Read the parcel description in the earliest recorded conveyance for a meetinghouse or burying ground already on the tract. Use the description’s date as a latest bound for the feature’s existence and for any use the deed expressly describes [S137], [S140]. If the deed only sets land aside, leave actual use undated. Check dated congregation records and grave markers to look for earlier worship or burial at the site [S140], [S141].

**Permission to build a mill.** Record the parties and any conditions in the permission clause [S164], [S166]. Require a later dated record or physical evidence tied to the tract before recording the mill as built [S164].

**Historical street and road names.** When a property notice or deed gives two names for a street, keep both with their dates or the document’s former and current labels. Keep each house number with the street name it modifies [S109]. Check both names on period maps or in a renumbering guide. For a boundary road whose name varies, use the side of the tract and the named adjoining lands to test whether the roads match [S110], [S111].

Convert French and Spanish units with the value for the grant's place, not one standard. Arpents appear in formerly French parts of the United States and varas in formerly Spanish ones [S77]. The arpent is both a length of about 192 feet and an area; as an area it is officially 0.84628 acre in Louisiana, Mississippi, Alabama and Florida and 0.8507 acre in Arkansas and Missouri [S78]. The vara varied by time and place [S79]; in Texas surveys it was about 33⅓ inches [S80]. Do not treat an arpent as an acre or a vara as a yard.

In colonial Virginia the vestry defined processioning precincts and owners renewed their boundaries every four years [S75]. In one 1755 Augusta County list a man attended two neighbours’ boundary walks, but neither attended his; their shared lines may already have been settled [S73]. Check every walk involving the tract. Compare the sequence of names with county road orders to reconstruct the route and test who lived nearby [S74]. The Virginia Transportation Research Council published Augusta County’s 1745–1769 orders and lists other county volumes [S76]. Test any proposed kinship separately.

**An adjoining tract that changed hands.** If the acquisition deed is missing in colonial Virginia, read the named adjoining owner’s will for who received that neighbour’s land, according to the available transcript and slides from Greenhalgh and Taylor [S302†], [S303]. Look for the recipients alongside the later holders in dated tithable lists and processioning returns. Use a shared tithable district as a locality lead [S303], [S304]. In each return, distinguish the land actually walked from the people present and the land omitted [S305]. Test the match against parcel descriptions; keep descent open until a deed, estate paper or other record connects the holders.

## 6. Pair migration deeds only after excluding namesakes

A sale in the origin county and a purchase in the destination county by the same name supports a proposed move [S6]. The same applies when someone buys and later sells the same acreage, which can suggest departure [S1]. Before you link them, rule out two different people with the same name. Use the parcel, spouse, witnesses and other people in each locality [S6]. Check that the county and state boundaries for each date are correct [S1].

**An adjoining family in both counties.** Compare the adjoining owners named in the boundary calls of each candidate’s dated deeds [S286], [S287]. If a surname recurs, use the adjoining owners’ own dated records to test whether they belong to the same family [S287]. Look for documented marriages tying that family to either candidate’s family and compare the marriage dates with the proposed move [S286], [S287]. Keep both candidates open when the recurring surname is the only link.

**Land claim at a proposed destination.** Enter an early Kentucky land application as a claim and trace the same tract to any assignment, sale or grant [S218], [S221]. Record who took the claim or title. Check any settlement certificate or supporting testimony for who settled the tract and when. A transfer alone leaves the claimant’s occupancy open [S221].

**Sale of a claim to an estate.** When an heir transfers their interest in a parent’s estate, record the interest as described and keep continued residence on the family property possible [S204]. Look for dated occupancy evidence after the transfer before inferring a departure [S132].

For a family that moved, get every deed in the county they left in which they were grantors, including deeds made or recorded after they seem to have gone, because a sale there could be completed after the move [S81]. Read each for the grantor's stated residence, and note where and before which official the acknowledgment was taken: the sale may name the new county, and the acknowledgment places the grantor where that official could act on that date [S81], [S28]. A clerk could wait for an acknowledgment from a grantor in another county before recording, so recording could follow by days or weeks [S28]. Treat a place found this way as a destination lead, and pair it with a purchase there only after excluding namesakes.

**A later heirs’ deed in a former county.** If a historical deed made after a suspected departure names the person you seek as an heir, use the decedent’s name and all the co-heirs’ names to investigate the earlier stay, according to Elder’s suggested follow-up [S292†], [S293], [S295]. Include unfamiliar given names and surnames when searching for the estate papers and dated local records. Leave residence and each heir’s exact relationship open on the deed’s heir list alone.

**Earlier residence from a destination deed.** In the earliest known purchase in the new Pennsylvania locality, read the buyer’s stated residence separately from the tract location [S200]. If the deed gives another place of residence, use it as an origin lead and look for the buyer in earlier census or tax records there [S197]. Keep the move date open until dated residence evidence brackets it.

**A gap between censuses.** If an ancestor drops out of the census, search grantor deeds in the last known locality for a sale around the gap [S117]. Use the date of the sale, stated residence and acknowledgment to test departure. At a possible destination, allow for arrival before the first known purchase, according to the presenter’s advice [S119†]. Search census, tax and other residence records before the purchase and use their dates to bracket the move [S118].

## 7. Return a per-instrument clue register

For each instrument, record:

- locator and instrument type as written;
- consideration, and your comparison with the going rate or "not compared";
- estate or reservation terms;
- each party's role and "of" place, verbatim;
- every other person named, with role: resident, adjoiner, witness, chain carrier, trustee, lender or acknowledging official;
- parcel comparison: calls, cited book and page, acreage, neighbours, part-of links.

**Diagram of a divided holding.** When deeds and wills send parts of a holding through different owners, draw a box for each parcel or share and connect it to the people who bought, sold or inherited it [S264]. Label each transfer with its type, date and record locator. Leave a gap where the next transfer is unresolved.

Then list each clue as a hypothesis. Name the record that would corroborate it: the probate case, an heir list, the wife's identity, or the migration pair. Name the same-name alternative it must survive. Hand every proof ruling to [evidence/proof judgment](evidence-proof-judgment.md).
