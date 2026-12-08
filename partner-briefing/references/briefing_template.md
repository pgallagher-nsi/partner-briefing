# Briefing layout and JSON format

## Section rules

| Section | What goes in | Length |
|---|---|---|
| Header | Partner name (title); "For: <public program name and notice number, or 'funding notice not found'>, <country> (<your role>, <partner role>)"; ID line: HQ city and country, EIN, UEI, website, look-alikes ruled out, with source markers; prepared date. Header lines carry public facts only: call date, time and attendees, and a funding notice found only in your organization's email, go in the INTERNAL section | 3 lines |
| Bottom line | 3 bullets: (1) fit with this opportunity's country and subject; (2) the most important risk or flag; (3) the biggest gap or what to confirm on the call. Judgments are fine if they rest on cited facts | 3 bullets |
| Profile | Founded; HQ and offices; countries (say if the list is self-reported); sectors; what they actually deliver (do the work themselves, or train or fund others to); size (latest revenue with fiscal year; staff count only if a source gives it) | 3 to 5 bullets |
| Leadership | Head of organization and 2 to 4 other key people, with titles and "as of" source; board chair if known. Flag title conflicts between sources | 1 to 3 bullets |
| Funding and track record | US government obligations: 5-year total by agency and the trend; largest relevant awards; awards in the opportunity's country; other donors (labelled as self-reported if from the website); directly relevant past projects | 3 to 5 bullets |
| Compliance flags | SAM.gov exclusions result; SAM.gov registration (third-party copy labelled as such, or "not checked"); single audits on file by year and any findings, and missing recent years; adverse news if any. If nothing found, say so plainly | 2 to 4 bullets |
| What we already know | INTERNAL bullets only: past contacts, meetings, joint bids, materials on file, who in your organization knows them. "No internal records found in <mailbox> and SharePoint" if none | 1 to 4 bullets |
| Questions for the call | 3 to 5 questions, each tied to a specific gap, flag or conflict stated above (no generic questions) | 3 to 5 bullets |

Every bullet carries a source marker, including "not found" bullets (cite where you looked) and the ID
line.

If the body runs over one page, cut in this order: extra Profile detail, extra awards, extra leadership
names, duplicate points between Bottom line and other sections. Never cut the founding year, a compliance
flag, a conflict between sources, an internal sensitivity note, or a relationship fact from the internal
section. Never shrink the font or margins.

## Page 2: team fit

See SKILL.md Step 5b. JSON key `team_fit` (format in the script's header). The page has a shaded
INTERNAL note, the comparison table, and, only when a funding notice was found, "Ideas to discuss" (2 to
4) and "Watch-outs" (1 or 2). Every table cell and bullet carries source markers. Example rows:

| Dimension | ExNGO | Partner | Complement or gap |
|---|---|---|---|
| Sectors | School feeding, WASH, MEL [8] | Agriculture, health [1] | Complement: partner covers agriculture [1,8] |
| Geography | Registered, moderate history [8] | 12 years in the target province [1] | Complement: partner's field presence [1,8] |
| Donor rules | USDA prime experience [8] | USAID sub only [3] | Gap: partner new to USDA rules [3,8] |

Every cell except the Dimension column carries markers, including Complement or gap. Without a funding
notice, keep only the rows that show a real complement or gap; if none is left, omit the table and say
so in the note.

## JSON format for scripts/build_briefing.py

```json
{
  "partner": "Example Health Alliance (EHA)",
  "org": "ExNGO",
  "subtitle": "For: USDA Food for Progress FY2027 (NOFO USDA-FAS-10606-0000-27-0000), Zambia (ExNGO prime, EHA sub)",
  "id_line": "Lusaka, Zambia; US office Washington, DC | EIN 00-0000000 | UEI XXXXXXXXXXXX | example.org | Not to be confused with Example Health Associates (Texas) [1,2,3]",
  "prepared": "2026-12-02",
  "prepared_for": "",
  "sections": [
    {"heading": "Bottom line", "bullets": [
      "Good country fit: 12 years in Zambia's Eastern Province [1]; two USAID agriculture awards there since 2019 [3].",
      "Flag: FY2024 single audit reported a material weakness in internal controls [2]. Ask what was fixed.",
      "Gap: no school feeding or commodity-management experience found [1,3]."
    ]},
    {"heading": "Profile", "bullets": ["Founded 2012 [1]. Revenue $4.2M, FY ending Jun 2025 [2]. Staff size: not found."]},
    {"heading": "Leadership", "bullets": ["Jane Doe, Executive Director; John Roe, Finance Director (website, as of Dec 2026) [1]."]},
    {"heading": "Funding and track record", "bullets": ["US government: $6.1M obligated FY2022 to FY2026, all USAID [3]."]},
    {"heading": "Compliance flags", "bullets": ["No active SAM.gov exclusions found for 'Example Health Alliance', 'EHA' or the UEI (searched 2026-12-02) [4].", "SAM.gov registration: active to 2027-05-01 per HigherGov (third-party copy, not checked in SAM.gov) [7]."]},
    {"heading": "What we already know", "bullets": ["INTERNAL: Met at a USDA partner meeting in March 2025 [5]. Call set for 9 Dec with the Executive Director [5]. Capability statement on file [6]."]},
    {"heading": "Questions for the call", "bullets": ["What corrective actions followed the FY2024 audit finding?"]}
  ],
  "sources": [
    {"n": 1, "label": "Self", "text": "EHA website, About and Team pages, accessed 2026-12-02", "url": "https://example.org/about"},
    {"n": 2, "label": "Gov", "text": "IRS Form 990 data and single audit via ProPublica Nonprofit Explorer", "url": "https://projects.propublica.org/nonprofits/organizations/000000000"},
    {"n": 3, "label": "Gov", "text": "USAspending.gov API, recipient UEI XXXXXXXXXXXX, accessed 2026-12-02"},
    {"n": 4, "label": "Gov", "text": "SAM.gov exclusions search, 2026-12-02", "url": "https://sam.gov/search/?index=ex"},
    {"n": 5, "label": "Internal", "text": "Email, 'USDA partner meeting follow-up', 14 Mar 2025"},
    {"n": 6, "label": "Self", "text": "EHA capability statement (copy held by ExNGO in its partner folder for EHA)"},
    {"n": 7, "label": "Third", "text": "HigherGov awardee page (copy of SAM.gov data), accessed 2026-12-02"}
  ]
}
```

(The organization above is fictional; it only shows the format.)

Notes:
- Source markers like [1] or [2,5] are rendered in small grey type.
- Bullets starting with "INTERNAL:" are shaded pink so readers see at a glance what must not be shared.
- The header automatically says "INTERNAL: do not share with the partner", because the briefing as a
  whole contains your organization's assessment.
- Keep each bullet to one or two lines.
