# partner-briefing

A Claude skill that prepares a cited briefing on a potential partner organization before a first call
about teaming on a funding opportunity. It is built for NGOs and firms that work with US government
funding.

Developed by Nascent Solutions and tested on real partner cases over four test rounds in December 2026.
The test materials are not published because they contain internal information.

## What you get

A Word file, normally three pages:

1. **Who the partner is** (one page): bottom line, profile, leadership, funding and track record,
   compliance flags, what your organization already knows about the partner (marked INTERNAL), and
   three to five questions for the call.
2. **Team fit** (one page, all INTERNAL): a table comparing your organization and the partner on
   sectors, geography, donor and compliance experience, languages, local presence and populations
   served, with ideas to discuss and watch-outs when a funding notice is available.
3. **Sources**: numbered, each labelled Gov (government record), Self (the partner's own materials),
   Third (third-party site) or Internal (your own email and files).

## What it checks

| Source | What it adds |
|---|---|
| Partner website and reports | What they do, where, leaders, funders (their own words) |
| ProPublica Nonprofit Explorer (IRS Form 990) | Revenue and officers, US nonprofits only; never salaries |
| USAspending.gov | US government awards and subawards by agency and year |
| SAM.gov exclusions | Debarment or suspension |
| HigherGov or Sweetspot | SAM.gov registration expiry, from a third-party copy |
| Federal Audit Clearinghouse | Single audits on file and any findings |
| Your Outlook and SharePoint | Past contacts, joint bids, your partner notes file |
| The funding notice and your capabilities file | The team-fit page |

## Safeguards built in

- Every line cites a source; anything not found is written as "not found", never estimated.
- Similar-looking organizations are checked and ruled out by ID number.
- Facts from your own email and files are marked INTERNAL. The build script refuses to produce the
  file if an internal source appears outside an INTERNAL line or in the header.
- Web searches never include your bid or anything from your email.
- No compensation figures are included.
- Each page must fit on one page without shrinking the font.

## Requirements

- Claude with skills and code execution turned on.
- The Claude desktop app, open while the briefing runs: USAspending.gov, SAM.gov and the Federal Audit
  Clearinghouse are read through its built-in browser. Without it, those checks are skipped and the
  briefing says so.
- The Microsoft 365 connector, for your Outlook and SharePoint. Without it, the briefing has no internal
  section and cannot read your capabilities file.
- The build script uses python-docx and LibreOffice (for the page check) in Claude's workspace.

## Set up

1. Download this repository.
2. Fill in `partner-briefing/references/org_config.md`: your organization's name and short name, where
   you keep one folder per partner, the name of your partner notes file, and your capabilities file.
   `org_config.example.md` shows a filled-in example for a fictional organization.
3. Create your capabilities file: a short document on your sectors, countries, donor and compliance
   experience, languages, local presence and populations served. Keep it current; each briefing shows
   its last-updated date.
4. Zip the `partner-briefing` folder (the folder itself, with SKILL.md inside it) and add it as a skill
   in Claude's settings.

The `partner-briefing.skill` file in the Releases section is the unconfigured version. If you install
it as is, Claude will ask for your settings each time.

## Use

Ask in plain words, for example:

> Partner briefing on Example Health Alliance (example.org) for the USDA Food for Progress Zambia
> opportunity. We are prime, they would be sub. Call on 10 January.

Attach or link the funding notice if you have it. Otherwise Claude searches your Outlook for it and
then asks. A briefing takes about ten minutes.

### Partner notes file

Keep one short document in each partner folder (named in your settings, "Partner notes" by default).
Record what email does not show, such as why a past collaboration ended, how responsive the partner has
been and who in your organization knows them, in short, dated, factual lines. Claude reads it for
every briefing and reports it as INTERNAL.

## Limits

- It searches only the mail and files the person running it can see.
- SAM.gov registration comes from a third-party copy, because SAM.gov needs a sign-in to show it.
- Records for organizations based outside the US are often thin: "not found" does not mean "does not
  exist".
- Website claims are the partner's own words and are not verified.
- The briefing prepares staff for a call. It is not a due diligence decision, and it is not legal,
  financial or compliance advice. Check any fact against its source before relying on it.
- Briefings contain internal information and your organization's assessment: do not share them with
  the partner.

## License

MIT. See [LICENSE](LICENSE).
