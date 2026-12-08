# How to query each source

Tested on 2026-12-02 and 2026-12-03. If a method stops working, say so in the reply and fall back to the
next option; never fill the gap with an estimate.

## Contents
0. Using the built-in browser
1. ProPublica Nonprofit Explorer
2. USAspending.gov
3. SAM.gov exclusions and registration
4. Federal Audit Clearinghouse (single audits)
5. Outlook and SharePoint
6. Other sources

---

## 0. Using the built-in browser

USAspending, SAM.gov and the audit clearinghouse block automated fetching, so they are read in the built-in
browser (it works only while the Claude desktop app is open on the person's computer).

- Work in one tab of your own. If the browser pane is not open, open it with `preview_start` and use the
  tabId it returns. If the pane is already open (the person may be using it), create a new tab with
  `tabs_create`, load your page with `navigate` on that tabId, and pass that tabId on every call. Never
  act on a tab you did not open. Close your tab when you are done.
- Prefer loading searches by URL (the exact URLs are given below) over typing into search boxes: it is
  faster, and it works even when the browser pane is hidden, when clicks fail.
- After loading a result page, check that the search term you sent appears on the page before trusting
  the result.

---

## 1. ProPublica Nonprofit Explorer (IRS Form 990 data)

Covers US-registered tax-exempt organizations only. Readable with WebFetch.

- Find the EIN: `https://projects.propublica.org/nonprofits/api/v2/search.json?q=<name>`
- Organization page (financials by year, officers, audit links and flags):
  `https://projects.propublica.org/nonprofits/organizations/<EIN without dash>`
- Structured data: `https://projects.propublica.org/nonprofits/api/v2/organizations/<EIN>.json`

What to take: the latest two or three fiscal years of revenue and expenses (state the fiscal-year end
month), officers' names and titles, and audit flags with their years. Do not take compensation.

Notes:
- Some large faith-based organizations are classed by the IRS as religious
  organizations and file no Form 990. Write "No Form 990 (IRS religious organization)" and use their
  annual report for size, labelled Self.
- Small organizations filing a 990-N postcard have no financial data here.
- Officer titles are often truncated in ProPublica ("President/ex"); prefer the website title and cite
  both if they differ.

## 2. USAspending.gov (US government awards)

The website blocks automated page reading, and direct requests from the workspace are blocked by the
network allowlist. What works: open https://www.usaspending.gov/ in the built-in browser, then run the
API calls from that page with the browser's JavaScript tool. (If an administrator later allows
`api.usaspending.gov` for the workspace, the same calls work with Python or curl.)

Step A, find the UEI (name search returns look-alikes; pick the right one by city and name):

```javascript
const r = await fetch('https://api.usaspending.gov/api/v2/autocomplete/recipient/', {method:'POST',
  headers:{'Content-Type':'application/json'}, body: JSON.stringify({search_text:'<NAME>', limit:10})});
(await r.json()).results.map(x => x.recipient_name + ' | ' + x.uei)
```

If autocomplete returns no UEI, run Step B with the name and read the recipient names it returns, then
Step C with the recipient_id to get the UEI.

Step B, profile by UEI (replace the UEI, country code and dates; fiscal years run Oct to Sep):

```javascript
const API='https://api.usaspending.gov/api/v2/';
const post=async(p,b)=>(await fetch(API+p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)})).json();
const UEI='<UEI>', CC='<ISO3 country code, e.g. CMR, MWI, CIV>';
const tp=[{start_date:'2021-10-01', end_date:'2026-09-30'}];          // last 5 fiscal years
const f={recipient_search_text:[UEI], time_period:tp};
const fields=['Award ID','Award Amount','Awarding Agency','Awarding Sub Agency','Start Date','End Date','Place of Performance Country Code','Description'];
const out={};
out.recipients=(await post('search/spending_by_category/recipient/',{filters:f,limit:5,page:1})).results.map(x=>[x.name,x.recipient_id,Math.round(x.amount)]);
out.byAgency=(await post('search/spending_by_category/awarding_agency/',{filters:f,limit:10,page:1})).results.map(x=>[x.name,Math.round(x.amount)]);
out.byFY=(await post('search/spending_over_time/',{group:'fiscal_year',filters:f})).results.map(x=>[x.time_period.fiscal_year,Math.round(x.aggregated_amount)]);
const allYears={recipient_search_text:[UEI], time_period:[{start_date:'2007-10-01', end_date:'2026-09-30'}]};
out.topGrants=(await post('search/spending_by_award/',{filters:{...allYears,award_type_codes:['02','03','04','05']},fields,limit:8,page:1,sort:'Award Amount',order:'desc'})).results.map(x=>[x['Award ID'],x['Award Amount'],x['Awarding Sub Agency'],x['Start Date'],x['End Date'],x['Place of Performance Country Code'],(x.Description||'').slice(0,70)]);
out.topContracts=(await post('search/spending_by_award/',{filters:{...allYears,award_type_codes:['A','B','C','D']},fields,limit:5,page:1,sort:'Award Amount',order:'desc'})).results.map(x=>[x['Award ID'],x['Award Amount'],x['Awarding Sub Agency'],x['Start Date'],(x.Description||'').slice(0,70)]);
// Grants and contracts must be queried separately (mixing award type groups returns an error)
const inC=async(codes)=>((await post('search/spending_by_award/',{filters:{...allYears,place_of_performance_locations:[{country:CC}],award_type_codes:codes},fields,limit:10,page:1,sort:'Award Amount',order:'desc'})).results||[]).map(x=>[x['Award ID'],x['Award Amount'],x['Awarding Sub Agency'],x['Start Date'],x['End Date'],(x.Description||'').slice(0,70)]);
out.inCountryGrants=await inC(['02','03','04','05']);
out.inCountryContracts=await inC(['A','B','C','D']);
JSON.stringify(out)
```

If the browser tab is on another site, navigate it back to https://www.usaspending.gov/ first: the calls
only work from that page.

Step C, recipient profile (legal name, alternate names, location, lifetime total):

```javascript
const j = await (await fetch('https://api.usaspending.gov/api/v2/recipient/<recipient_id>/?year=all')).json();
JSON.stringify({name:j.name, uei:j.uei, alt:j.alternate_names, loc:[j.location.city_name,j.location.state_code,j.location.country_name], types:j.business_types, total:j.total_transaction_amount})
```

Subawards to the partner (where it was a sub to another prime), from that page:

```javascript
const r=await (await fetch('https://api.usaspending.gov/api/v2/search/spending_by_award/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({subawards:true,filters:{recipient_search_text:['<UEI or NAME>'],time_period:[{start_date:'2007-10-01',end_date:'2026-09-30'}],award_type_codes:['A','B','C','D']},fields:['Sub-Award ID','Sub-Awardee Name','Sub-Award Amount','Sub-Award Date','Prime Recipient Name','Prime Award ID'],limit:10,page:1,sort:'Sub-Award Amount',order:'desc'})})).json();
JSON.stringify(r.results||r)
```
Run it a second time with `award_type_codes:['02','03','04','05']` for grant subawards.

For non-US organizations, run the subaward search with several terms: the acronym, the English name,
and two or three distinctive words from the local-language legal name (records often truncate words,
e.g. "DEV" for "Developpement", so use the words least likely to be shortened). An empty result for the
English name alone is not evidence of no US funding.

How to report:
- Amounts are obligations. Say "obligated" and give the fiscal-year range.
- Award Amount on the largest awards is the total obligated to date; a terminated award may show the
  full planned amount. If you know of a termination (from news or the partner), say so.
- Subawards (the partner as a sub to another prime) are reported inconsistently; if you find none, write
  "no subawards found (prime reporting is incomplete)" rather than "no subawards".
- Non-US organizations rarely appear. "No USAspending record found for <name>" is a valid finding.
- Cite as: USAspending.gov API, recipient UEI <UEI>, accessed <date>. Link
  `https://www.usaspending.gov/recipient/<recipient_id>/latest` for readers.

## 3. SAM.gov exclusions and registration

SAM.gov blocks automated reading and its internal APIs must not be called directly. Use the website in
the built-in browser like a person would:

Exclusions (debarment, suspension). Run one search each for the name, the acronym and the UEI:
1. Load this URL in your tab, replacing TERM (URL-encode spaces as %20) in both places:
   `https://sam.gov/search/?index=ex&page=1&pageSize=25&sort=-relevance&sfm%5Bstatus%5D%5Bis_active%5D=true&sfm%5BsimpleSearch%5D%5BkeywordRadio%5D=ALL&sfm%5BsimpleSearch%5D%5BkeywordTags%5D%5B0%5D%5Bkey%5D=TERM&sfm%5BsimpleSearch%5D%5BkeywordTags%5D%5B0%5D%5Bvalue%5D=TERM`
2. Wait about 5 seconds, then use `find` for "No matches" and for "Showing".
3. A "No matches found" heading means no active exclusions under that term. "Showing 1 - n of N
   results" means there are matches: read each result's name, UEI and address, and decide whether it is
   the same organization.
4. Report "No active SAM.gov exclusions found for '<terms searched>' (searched <date>)". Never say
   "the organization is not excluded" more strongly than the search supports.

Fallback if the URL method fails: open `https://sam.gov/search/?index=ex`, find the textbox named
"New Search", type the term, press Enter. If clicks fail because the pane is hidden, set the box with
`form_input` and submit.

Registration status (active, expiry date): the public entity search does not return records without a
SAM.gov sign-in.
- Always check HigherGov, a free site that copies SAM.gov data. Find the organization's page with a web
  search for `highergov <organization name> awardee` (do not guess the URL: guessed URLs have landed on
  other companies), open it, and confirm the UEI on the page matches before using it. Report "SAM.gov
  registration: active, expires <date>, per HigherGov (third-party copy, not checked in SAM.gov)",
  labelled Third.
- If HigherGov has no record, try Sweetspot, another free copy of SAM.gov data: web search
  `sweetspot <organization name> <UEI>`, open the contractor page on sweetspot.so, confirm the UEI
  matches, and report "SAM.gov registration: expires <date> per Sweetspot (third-party copy, not
  checked in SAM.gov)", labelled Third. Say "active" only if the page says so.
- If neither site has a record, report "SAM.gov registration status: not checked (needs sign-in)".
- If the person asks, they can sign in to SAM.gov in the browser themselves and you can then read the
  entity record. Never ask for or type their password.

## 4. Federal Audit Clearinghouse (single audits)

Organizations that spend $750,000 or more of US federal funds in a fiscal year ($1,000,000 for fiscal
years beginning on or after 1 October 2024) must file a single audit with the clearinghouse within nine
months of year end. The threshold is federal spending, not total revenue. Its search page is a plain GET form, so load
results by URL in the browser (WebFetch and direct API calls are blocked):

- By EIN (digits only, no dash) or UEI:
  `https://app.fac.gov/dissemination/search/?audit_years=all_years&ueis_and_eins=<EIN or UEI>`
- By name: `https://app.fac.gov/dissemination/search/?audit_years=all_years&entity_names=<name>`
  (Run the EIN search and the name search: older records are often filed under the EIN only, and the
  UEI search can miss them.)
- Use `get_page_text` to read the results table: name, EIN/UEI, acceptance date, audit year (AY),
  cognizant or oversight agency. Open a report's summary page for findings (material weakness,
  significant deficiency, questioned costs, going concern).
- "All years" covers audit years 2016 onward.

How to report: list the audit years on file and any findings. The FAC shows only submissions that are
complete and accepted; audits that have been submitted but are still awaiting certification are not
public. So if recent years are missing, write "No accepted single audits on file after FY<year> (FAC
search by EIN and name, <date>); later years may be pending" and add a neutral question for the call
(for example "Which audit years are filed with the FAC?"). Never describe missing years as a compliance
failure, and never conclude the audits were not done or not submitted.

## 5. Outlook and SharePoint (Microsoft 365 connector)

- Mail: search the full name, the acronym, and the website domain (for example `example.org`) with
  `outlook_email_search`. Page through results if there are more. Read the five to ten most relevant
  threads in full with `read_resource`, especially the most recent and the earliest.
- Email signatures are useful evidence of current titles and office locations; cite as Internal.
- SharePoint: `sharepoint_folder_search` for the partner name, and look in
  the partner folders location in `references/org_config.md` (one folder per partner, usually named by
  acronym). Capability statements there are the partner's own words (label Self, note "copy held by
  <short name>").
- Documents the partner sent your organization privately by email (concept notes, sample budgets, pricing, call
  times) are labelled Internal, and facts from them go in INTERNAL bullets.
- Funding notice: search mail for the funder/program name, the country, the subject, and words like
  NOFO, RFA, solicitation, "call for proposals", plus any opportunity number. Attachments can be read
  with `read_resource` on the attachment URI.
- The search only covers what the person running the skill can see. Say so in the reply if the results
  look thin.

## 6. Other sources

- Leadership changes and big events: a web search for "<name> president CEO" or "<name> board chair"
  plus the current year, and news about US award terminations.
- Third-party profiles: DevelopmentAid, Devex, Candid/GuideStar, Charity Navigator, MIT Solve, HigherGov, Sweetspot.
  Label Third.
- Other records of the same organization: USAspending recipient search by name (Step B) also returns
  loans (for example PPP loans) and second UEIs; a "dba" name or a company at the same address is worth
  one line and a question for the call.
- IATI (non-US donors' published projects): https://d-portal.org/ search by organization name. Label
  Gov when the publisher is a government donor.
