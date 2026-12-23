---
id: "historical-streetscape-photo-identification"
title: "Place and date a building in a historical streetscape photograph"
summary: "Identify a building in an old street view or panorama using sightlines, nearby landmarks, maps and dated descriptions of the site."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "HISTORICAL-STREETSCAPE-PHOTO-IDENTIFICATION-01", "text": "A hidden site supplies no evidence that its building was absent."}]
handoff: ["repository-photograph-collection-search", "family-photograph-attribution-and-dating", "historical-map-record-recovery", "historical-newspaper-section-search"]
checked: null
checked_basis: null
capabilities: {"browse": ["public historical records and finding aids", "public gazetteers and elevation data"], "local_script": ["geodesic calculations, terrain profiles and viewshed maps"], "extensions": [], "data_transfer": ["third-party-tool", "publish"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Places and maps", "order": 3920}
---

# Place and date a building in a historical streetscape photograph

Use this recipe when you have the photograph of a historical street or landscape and need to identify one building or establish when it could have appeared as shown. Use [repository photograph search](repository-photograph-collection-search.md) to find additional views and [historical maps](historical-map-record-recovery.md) to resolve a dated street or parcel. Use [family photograph attribution](family-photograph-attribution-and-dating.md) for a person's identity. Facial resemblance supplies no identity evidence. Record a person's recognition as their attributed claim.

## Contents

- Orient the view
- Seek local identification leads
- Test the site and sightline
- Check function and date against written records
- Return the identification

## Orient the view

For a panorama, establish the camera position and direction of each frame before assigning names to buildings. Scan the horizon and outer edges at usable resolution. Carry a fixed landmark into any overlapping frame and compare which features appear to either side and in front of it [S3].

If the historical photograph fails to line up with a modern view of the candidate street, face both ways along the street in public street-level imagery [S90 @2026-12-12]. In Google Street View, drag the panorama to turn in place [S91 @2026-12-12]. Keep the historical photograph local and check which heading puts a surviving landmark on the same side of the frame [S90 @2026-12-12].

When street-level imagery ends before a historic house or cemetery, inspect the site from above and compare its position relative to roads or streams [S94 @2026-12-12]. In Google Maps on a computer, switch to **Satellite** using the layers control and pan from a public junction [S95 @2026-12-12]. Keep the historical photograph and private location details local.

When a background building is hard to place, find a later photograph taken from nearly the same position. Align the views on a recognizable building and compare where the target falls relative to it. Allow for altered outlines and treat apparent similarity in scale as a lead [S79] [S80].

On a return visit, bring a copy of the older photograph. Before taking a repeat view, move the camera until stable foreground and background features, such as rocks, ridges or peaks, line up with their positions in the older view. Keep the original viewpoint provisional if you cannot revisit the site or align those features. Leave any suspected removal or infill open when alignment is the only evidence. [S127]

Open the repository’s full frame before using arrows in a published crop to place property boundaries. Record the marks as the author’s proposed boundaries and check where they fall against a dated plan [S38].

For a single landscape frame with proposed horizon labels, ask the user where the camera stood and which way it faced if either is missing. A position alone leaves the heading open. Use the user's account or a mapped landmark to resolve it [S10].

Check a legible building number against a dated map or catalogue description, including numbers on structures at the edge. Start with Brander’s 1908 *Berga 13* record for the camera direction [S2]. Kyläkoski locates its number on the small white building at the right edge of the view [S1].

When a handwritten note names only a district, record that wording separately from any street address in the catalogue [S76] [S77]. Check what supports the more precise address even if the catalogue description no longer names the site. Compare the visible buildings with dated views or drawings of that address. If they conflict, keep the address provisional and test other sites within the area named in the note [S76].

For a corner building cropped at the edge, identify which street the visible façade faces [S26]. Use the mapped junction and a neighboring landmark to test the camera’s approach in each view, even when the crops look alike [S26] [S27].

When a dated notice names a corner and the side street is hard to see in the photograph, look for a visible landmark on the street’s mapped continuation [S64]. Trace the line back to the intersecting frontage to test which building occupies the corner. Kyläkoski’s search-result excerpt uses the Runeberg statue to propose a foreground match on Eteläesplanadi [S62†]. Check which corner parcel fits the building record before settling the match [S63].

## Seek local identification leads

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The building crop goes to Google Lens. The original photograph or its metadata may identify living people or disclose a private location. Crop out people, remove identifying text and strip file metadata from the copy. Clear the [privacy gate](../SKILL.md#privacy-gate) before uploading.

Upload a building-only crop to Google Lens after clearing the gate to look for other views of the scene [S78 @2026-12-12]. Trace a similar image on a repost or encyclopedia page to its holding institution’s catalogue. Carry the catalogue’s locality and any qualifiers into the site comparison as a lead [S76 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: publish --> The building crop and historical locality go to the newspaper editor and readers. Omit identifying details about living relatives, people pictured and current occupants. Clear the [privacy gate](../SKILL.md#privacy-gate) for the submission, publication and reply route.

When the family locality is known and the house is still unidentified, submit a building crop to the newspaper serving that locality after clearing the gate. Ask readers who recognize the building to reply through a route agreed with the editor [S36]. Record each suggested site and the reader's basis for recognizing it as an attributed lead [S37].

**Privacy gate:** <!-- privacy-gate: publish --> The building crops and any historical locality go to the social-media service and the group's audience. Crop people out, strip identifying metadata and omit details about living relatives and current occupants. Clear the [privacy gate](../SKILL.md#privacy-gate) for the post and its audience.

When a distinctive building remains unidentified, post a building crop to a local history group on social media after clearing the gate and ask for the building’s historical location [S73] [S37]. If several photographs may show the same building, include complementary building crops in one request [S73]. Record the suggested site and the detail the respondent recognized as an attributed lead. Check it against an independently located view before naming the building [S37].

**Privacy gate:** <!-- privacy-gate: publish --> The public Finna item link and historical place question go to the local history group and its hosting service. Check whether the linked record shows or names anyone who may be living. Omit private family details and clear the [privacy gate](../SKILL.md#privacy-gate) for the post and its audience.

When seeking local help with an unidentified Aalto teaching slide, share the individual public Finna record link with the local history group after checking the item’s usage rights and clearing the gate [S97 @2026-12-12] [S98 @2026-12-12]. Use the record link so readers can inspect the available image and find the item’s contact form where offered [S97 @2026-12-12] [S99 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> The building crop and any village name drawn from a family letter go to the local intermediary and anyone they consult. Crop people out of the copy and keep the rest of the letter private. Clear the [privacy gate](../SKILL.md#privacy-gate) for those recipients and follow the [Living people rule](../SKILL.md#living-people).

On a visit, show the building crop to a local proprietor after clearing the gate and ask them to consult someone who knows the area. If the person they consult cannot place the house from the image, extract the village name from the family letter. Use that place name to ask the local contact to relay the question to a willing resident who can point out the building [S36].

## Test the site and sightline

When a historical photo shows a different building on the same road, use its known house number and a second known house number to suggest a stretch to search for the target address, as reported in the supplied WikiTree transcript excerpt [S8†]. Before carrying that stretch onto a modern map, check the historical street side, lot order and any renumbering against dated plans or address records [S9]. Verify the exact lot and whether the building survives separately.

When a house description names a creek and a crossroads, locate both on a public topographic map and shortlist sites that fit the described position relative to them [S81] [S82]. Keep the photograph local and compare the building details still legible in the print with public views of those candidates [S81]. Leave the identification open if those details fit more than one building.

When a former resident remembers different brick colors on different storeys, test the mapped candidate house using a public or supplied view of its exposed rear wall [S83]. Compare the color storey by storey and leave the comparison open wherever the view conceals the brickwork or its color [S85].

When a street photograph shows a gateway beside a known frontage, look across the opening for the neighboring building [S67]. Treat that placement as a lead and check it against a separate dated view of the neighboring address. For Eerikinkatu 15 and 17, use Brander’s 1907 view in Helsinki’s Kamppi survey for the comparison [S68].

Match two landmarks in the background to their mapped positions and check which candidate building falls along the resulting line of sight. Keep the match provisional if more than one candidate fits. For the rear Berga building, Kyläkoski tests Berga 14 using Strömsten 1 and Taipale 7 as background landmarks [S1].

On a dated elevated photograph of the area, trace the original sightline from the camera position past a recognizable landmark on the side indicated by the original view. Check which background building the line reaches. Keep the placement provisional if the viewpoint or the line past the landmark can only be estimated [S79] [S80].

When two buildings appear directly opposite each other in an oblique view, plot both footprints and the camera position on a period plan. Check whether the footprints face each other across the road or only appear aligned from that viewpoint [S57] [S58].

When a printed streetscape has a recognizable street, use its alignment to test the positions, façade directions and proportions of identifiable buildings against a period plan and dated views [S114] [S115]. If those checks show that the illustration moves or distorts recognizable buildings, require independent evidence before placing any unidentified buildings in the foreground [S114].

When a village drawing and a modern map suggest the same house site relative to a church and its fortifications, compare any cellar details in the drawing with the visible or documented cellar at that site [S123]. Check whether nearby houses share those details [S124]. Keep the cellar match provisional if the details fit several houses or dated building evidence leaves the cellar’s continuity from the depicted phase uncertain [S124] [S125].

For a building in a garden or other grounds, use the elevation drawing to test the visible façade and the site plan to test the setting. Plot a candidate camera position on the plan and check whether neighboring buildings and foreground features such as growing frames and greenhouses fall where the photograph shows them [S76]. Keep features drawn as proposals provisional until a dated view or record shows they were built [S59].

When a newspaper caption and a photograph catalogue give different names for a site, compare the newspaper image with a view from the other side [S92]. Use the site plan to check whether each label refers to the plot, the main building or a smaller structure [S93]. Keep each name with its source and apply both names to the same building only when the views and siting support the match [S92] [S93].

If the target is small in the frame, enlarge it locally and keep the full view for orientation [S22]. Use a named background building to orient a second ground view taken from a different direction [S22] [S23]. Test the match in a dated aerial photograph by checking the target’s position relative to the street and neighboring buildings [S22].

When low water exposes foundations, compare the group of visible footprints with a dated cadastral plan and pre-inundation aerial views [S70] [S71]. If ground photos leave the layout unclear, look for a low-water overhead view or take one while the walls are exposed [S70] [S71] [S72]. Test a long wall against both the mapped building footprints and the boundary of an adjoining enclosure such as a cemetery. Leave the wall’s identity open until its alignment distinguishes the two [S70] [S71].

Use a known landmark to locate the candidate in the wide view, then compare the arrangement of its gable windows with an identified close-up [S65] [S66]. If a lighter building stands out in another distant view, leave its identity open until a matching window pattern or another distinctive feature ties it to the identified building [S65].

When only part of a building shows, compare the visible chimney profiles with those in a dated view from higher up [S69] [S66]. Keep the match provisional if the chimneys could belong to a neighboring building.

When views of different foreground properties show an unidentified cluster in the background, enlarge the backgrounds locally [S38] [S39]. Match a distinctive pair of buildings across the views and use their positions relative to a mapped building in the same cluster to place them on a period map [S38].

Before treating a missing building as a date clue, plot the sightline from the camera to its site. Check the frame edge and intervening terrain, vegetation and structures. A hidden site supplies no evidence that its building was absent. Kyläkoski reports that a rock hides the largest Berga building in Brander’s National Museum tower view [S1].

If terrain hides the site, look for a dated photograph from a viewpoint that clears the obstruction [S1]. For the Berga group, compare the tower view with Brander’s 1908 northwest view from Apollonkatu [S1] [S2].

For a small target in a wide view, gauge its footprint on a dated plan, as Kyläkoski suggests for the South Harbour cookhouse in a search-result excerpt on Helsinki’s 1878 plan [S28†] [S29]. From each camera position, estimate how wide the footprint would appear in the photograph and check whether the image resolves detail at that scale [S30]. If the building would be too small to distinguish, leave its presence open even when the sightline is clear.

Compare the gap between the target and a known building with a plan for the photo period [S18]. For each candidate site, check whether another mapped building would be visible in that gap from the camera position [S19]. Use an unobstructed gap to narrow the candidates and keep the identification provisional [S18].

When a photographed row lies near a mapped parcel boundary, compare its alignment with footprints on both sides [S25]. If the row is indistinct in a second view, keep that view’s parcel attribution provisional until another landmark fixes the side. In Kyläkoski’s search-result excerpt, a shed row drawn on Taipale maps is a proposed match to buildings on the adjoining Tykistöpiha side [S24†].

For a proposed summit or ridge label, use the country's official gazetteer or mapping agency. In the United States use the USGS Geographic Names Information System (GNIS) [S11 @2026-12-11]. Search by feature name and use the area around the viewpoint to filter the results locally. Retain the record locator and coordinates of each plausible same-named feature for the sightline test [S10 @2026-12-11] [S11 @2026-12-11].

Recompute each candidate's distance and initial bearing from the camera with an inverse geodesic calculation on the reference ellipsoid in Python. Use the gazetteer coordinates and compare the results with any distances and bearings printed on the image [S10] [S12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The labeled photo and camera position go to the second AI service. The photo may depict living people and the coordinates may disclose where a living photographer stood. Clear the [privacy gate](../SKILL.md#privacy-gate) for that transfer. Crop people and strip identifying metadata from the copy. Keep the check local until the transfer is cleared.

For a second opinion, send the labeled photograph and camera position to a different Python-capable assistant after clearing the gate. Have it recompute the measurements from the official coordinates and compare them with the existing labels [S10].

Choose a public elevation model with coverage along the route. Check USGS 3DEP for bare-earth elevations or NASA SRTM for radar-derived elevations [S13 @2026-12-11] [S14 @2026-12-11].

Compare the straight sightline from camera height to target height with intervening elevations, allowing for Earth curvature. Mark the sightline marginal if uncertainty in the viewpoint or elevations could erase the clearance over a nearer ridge [S10] [S15]. Mark any missing stretch unverified, even when the sampled ground on both sides is low [S10] [S14].

If both a 3DEP bare-earth model and SRTM cover the route, compare their heights at the same locations in common units on the same vertical datum. Record the size and direction of any systematic difference and check whether it changes a marginal sightline [S10] [S13] [S17]. Treat vegetation as one possible influence on the radar elevations [S17].

Compare the bearings relative to the camera heading with the positions and left-to-right order of the labels in the photograph. Use a fixed landmark as an anchor where possible. Report terrain visibility and label alignment for each feature separately. Keep the identification provisional if several candidates fit the same part of the horizon [S10].

## Check function and date against written records

Use the deceased owner’s address from a historical address card or other dated address record to plot a candidate site relative to an identified neighbor [S40] [S41]. Compare the family’s historical address entries before and after the exposure. If they agree, keep the match provisional until the view or another dated record distinguishes the building from other structures at that address [S40].

Compare the photograph’s exposure date with the documented years the person owned the business. If the exposure predates that interval, label it in your notes as an earlier street view. According to the available excerpt of the Grand Isle, Maine, video, the speaker reports a 1905 exposure and ownership from 1908 to 1912. Keep that comparison provisional until the photograph’s subject and date and the ownership years are corroborated. The speaker suggests the person may have been a carriage dealer in 1905. The source description is based on the available excerpt. [S128]

When the view shows a structure the caption leaves unidentified, search the period street or site name in newspapers around the image date. Compare the reported location and use with what the photograph shows. Kyläkoski reads the frames in the Temppeliaukio photograph against the clothes-drying racks described in *Helsingin sanomat* on 22 July 1927 [S4].

When a caption leaves a small structure unnamed, inspect other period photographs filed under the street or district even if their captions omit the suspected use. For a possible coffee kiosk, look for cups on tables and people drinking beside the structure. Treat the visible activity as a lead to its function [S103].

When a period account places a feature to the left or right, trace the writer’s approach to the named landmark on a period plan [S61]. Assign left and right from the writer’s direction of travel at that point. Check the indicated side against a second description of the terrain and a period photograph, as in the exhibition entrance comparison reported in the supplied Kyläkoski excerpt [S60†]. Keep the placement provisional if the photograph only locates the landmark.

When period advertisements place a building relative to a landmark, compare the location wording across dated issues [S54]. Locate the landmark as it stood at the date of the view, then inspect the indicated frontage and compare the visible storey count with a dated building description [S54] [S55]. Keep the match provisional if the building dates disagree or several buildings fit the location and storey count [S54] [S55] [S56].

Use fixed landmarks and street angles to test the viewpoint suggested by a building illustration in an advertisement. Then test the architecture against dated exterior photographs. Use the written construction sequence to match roof heights to building sections, and compare the window count along the same frontage and how far the building extends toward the next street [S86]. Mestaritalo’s building history identifies a Fazer advertisement that extended the first factory building across parts of the block built in later phases [S87].

When a photographed building shares the orientation of a proposed dwelling on a site plan, treat that agreement as a lead [S57] [S59]. Use a second viewpoint to compare the visible materials and façades with the drawing and test whether a barn or other outbuilding fits the evidence. Keep the function open if the visible details fit both candidates [S57].

When a catalogue calls exposed masonry foundations, compare the photograph with the account of the excavation [S104] [S105] [S107]. Record room divisions and hearth remains separately from the interpretation that the walls enclosed heated cellar rooms [S104] [S106]. If period accounts consider a main building or an outbuilding, record what each cites for its proposal, such as higher ground for the main building’s site or the form of a hearth for a possible brewery [S104]. Keep the building’s identity and use open while the evidence fits more than one interpretation [S107].

When a crop leaves a structure’s function unclear, extend the newspaper search beyond the exposure date to illustrated retrospectives on the site or its suspected use [S52]. Match the crop to a fuller reproduction before using the newly visible parts and caption to test the identification. Record the issue date and any exposure date given for the photograph [S53].

When two illustrated reports on the same building repeat nearly the same text, inspect the photograph in each issue for a different view. Keep the issue locator and the visible frontage with each photograph [S86].

When a parish entry names an inn, look for a corresponding emblem above an entrance or on a sign in photographs of candidate buildings [S42] [S43]. Compare the building’s size and street position with a historical village map. Treat the emblem as a lead until a dated record places the named inn on the parcel [S42] [S44].

For a demolished hotel, check local museum bulletins for the historical junction and other businesses in the building. Use those details to test the photo match and record the hotel operator separately from the building owner [S83] [S84]. If a bulletin mentions elevations or floor plans without a repository, record the drawing lead and leave its holder open [S84].

For a building that served as both a business and a home, read the window advertisements and mark where the signs sit relative to each doorway. Use that arrangement to propose customer and household entrances. Leave a doorway’s destination open when its position is the only clue [S31] [S32]. If a deed names an office without placing it within the premises, orient a second view by an adjoining landmark and use a ticket or freight window to propose the office location. Keep the match provisional until a dated plan or description connects the window to the office [S31] [S33].

Use dated guides, planning histories and reports of changes to bound the visible state of an identified structure [S5], [S6]. Check whether an account describes construction, a conversion or completed demolition. For the Töölö pavilion, find its position on the walk and the occasion for its construction in *Helsinki ympäristöineen*, 1889, p. 81 [S7]. Read the construction and conversion account in Helsinki planning report 2013:2 and compare the pavilion photograph with Fig. 161 on p. 126 for the later view of the site [S6]. Check the replacement landscaping Kyläkoski cites from *Isänmaan ystävä* on 9 July 1897 for a latest bound on removal [S5].

**Old Point Comfort lighthouse.** Before dating a postcard by its lighthouse, match the visible structure to the permanent tower. The National Park Service dates that tower to 1802 and identifies the earlier 1775 installation as a navigational light. Use 1802 as the earliest possible date for a view showing the completed permanent tower. Keep a caption or indistinct light as a place lead, and date the scene separately from the postcard’s issue or mailing. [S126]

When a photograph clearly shows a vacant lot, match it to the parcel record and test the vacancy against the site's construction chronology [S34]. Use the earliest dated evidence of the building standing to set the latest bound for a preconstruction view. If the record gives only a first-use year, keep that year as an inclusive upper bound [S35].

When a real estate listing gives a construction year, record it as the listing’s claim. Compare it with the local settlement chronology and trace the basis for the listed year [S94]. Use only the date or range that dated records or physical evidence support for the part of the building shown in the photograph [S96].

To test for additions at a junction, align dated views from the same side using background buildings that appear in both. Use the two exposures to bound construction only if the earlier view clearly shows the site and the later view places the addition there [S38].

When a later view shows one roof over what may have been adjoining buildings, start with a labeled photograph taken before the work. Record the caption’s left and right identifications as attributions [S88] [S89]. Match the earlier façades to features still visible in the later view. Leave the position of the old join open if the later view conceals it [S88] [S87].

When the exposure falls in a documented gap between a main building’s destruction and its replacement, rule out both versions. Check the smaller buildings at the site against their own dates [S25]. Kyläkoski’s search-result excerpt rules out Hesperia’s main restaurant in Hoffers’s panorama [S24†]. The museum dates the panorama to 1866 [S3], between the 1858 fire and the 1873 replacement, while an 1865 plan still shows other buildings near the shore [S25].

Date the scene in an illustration against the building’s fire and rebuilding history [S111] [S112]. For a post-rebuild view, distinguish the parts that survived from those rebuilt and assign features to the earlier date only when the evidence places them there [S112]. For Boston’s Old State House in 1726, label the 1791 engraving as a view of the building after its 1748 reconstruction within brick walls that survived the 1747 fire [S112] [S113].

When a later streetscape shows the site of a demolished building, locate the former frontage from the dated address or junction. Use nearby buildings in the frame to illustrate features the written record gives for the lost building, such as material and storey count [S74]. Label those buildings as comparisons and leave the lost building’s undocumented features open [S75].

When a historical record gives the address of a standing building, check the site’s demolition and rebuilding dates. If the earlier structure was replaced, compare the two footprints before placing the earlier frontage in a modern view [S120] [S121]. Ellerstadt’s 1838 town hall was built slightly north of the earlier hall associated with the same address [S121].

When a pre-demolition photograph survives alongside a later reconstruction, use the photograph for features visible at the time of exposure [S122]. Label the reconstruction with the building phase it draws on and require dated evidence before assigning depicted features to an earlier phase [S120] [S122]. Estes’s correspondent describes the wine-barrel carving of Ellerstadt’s former Red Lion Inn as a conjectural view based on the building that stood before demolition [S120].

When a guide links an earlier building name to a later use, check which structure the later use occupied, especially at a site with several buildings. Check the building history for alterations before rejecting a match on appearance, and use period photographs to record the earlier features [S20] [S21]. Białystok’s Syrena cinema occupied the Barbican Mission’s former St. Paul’s chapel, which lost the tower shown in early photographs [S21].

When a postcard shows a church associated with an earlier mission, compare the date of the view and the church’s construction date with the date of the family event [S108] [S109]. If the event predates the building, label the view as later context and look for the meeting place in mission accounts from the event period [S110]. At Grande Ligne, an 1845 report locates worship in the mission house [S110], decades before the 1884 Roussy Memorial church pictured on the postcard [S108] [S109].

When a sketch is titled for an estate, compare the depicted building’s material and storey count with a contemporary description before identifying it as the main house [S50]. If those details conflict, test another building on the estate, as in the mill hypothesis reported in the supplied Dzen excerpt [S49†]. For a possible mill, compare the positions of the building, dam and pond in the sketch with the documented layout and any recorded direction from the house [S50] [S51].

At a watermill site located on a historical map, inspect public street-level views for a low building beside the stream [S117]. Check whether the slope and channel could have carried water to a wheel beside or beneath the building [S117] [S118]. Record dressed corner blocks as a construction detail [S117]. Keep the mill and outbuilding possibilities open until a dated plan, an inventory description or a feature such as a wheel pit ties the building to the wheel site [S118] [S119].

For a printed cityscape based on earlier sketches, use the sketch date to interpret the scene and record the print’s production date separately. For Hollar’s *Great View of Prague*, use 1636 for the Petřín sketches and 1649 for the etching [S45] [S46]. Check whether a feature appears in the earlier drawing before assigning it the earlier date [S47].

For Hollar’s Prague view, consult National Gallery Prague’s drawing record K 33360 for the earlier view [S47 @2026-12-11]. Use the National Gallery of Art’s record 1969.3.10 for an impression of the 1649 etching [S48 @2026-12-11].

If the catalogue dates a volume from its preface, retain that qualifier in the book citation. For Milner’s *The Gallery of Geography*, record 1864 as the preface date [S116]. Leave the illustration’s creation date open until a dated original or other evidence dates the image itself [S114].

## Return the identification

Give the photo and map locators, the camera position or candidate positions, the anchors visible in each view, and the date bounds with their sources. List the features outside the frame or hidden by obstructions and the candidate identifications still open.

To illustrate a vanished building group, make a local overlay of its reconstruction on modern drone imagery or another aerial view [S100]. Align it at excavated features, such as foundations or a well, whose documented ground positions you can locate on the aerial view [S100] [S101]. Label the result as a reconstruction and leave individual placements open where they depend on the artwork alone [S102].

If the identification needs an overview map, use the checked coordinates and plot a viewshed for the sector the camera faced. Test terrain cells for clear sightlines with Earth curvature enabled. Mark visible, blocked and unverified terrain distinctly [S10] [S15]. Use an azimuthal equidistant projection centered on the camera to preserve distance and bearing from that point [S16].

When illustrating the sightlines, plot a side profile for each feature showing the terrain and the straight line from the camera to the feature. Mark the clearance at the intervening ridge for a marginal sightline and label any vertical exaggeration [S10].
