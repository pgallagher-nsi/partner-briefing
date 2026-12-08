---
name: partner-briefing
description: Research a potential partner organization (NGO, firm, university) and produce a cited pre-call briefing for staff of an NGO or firm, with one page on who the partner is, plus a second page of team-fit ideas on how your organization and the partner could complement each other for the bid. Draws on the partner's website, ProPublica (IRS Form 990), USAspending.gov, SAM.gov exclusions, HigherGov, Sweetspot, the Federal Audit Clearinghouse, the funding notice, your organization's capabilities file, and your own Outlook and SharePoint. Use this whenever someone asks for a partner briefing, partner prebrief or partner due diligence, says "brief me on [org]", "we have a call with [org]", "research this partner", or wants to know who an organization is before teaming on a funding opportunity as prime or sub, even if they don't say "briefing".
---

# Partner briefing

A staff member has a first call coming up with an organization you might team with on a
funding opportunity. They need one page they can read in five minutes that tells them who this
organization really is, whether it fits the opportunity, what risks to probe, and what your organization already
knows about it. Everything on the page must be traceable to a source, because staff will repeat these
facts to colleagues and sometimes to donors.

The most common ways this goes wrong, in order: researching the wrong organization (similar names are
everywhere), stating a website's self-description as fact, inventing a figure to fill a gap, wording a
fact more strongly than its source does, leaking a sensitive internal email into a document that gets
forwarded, and running long. The steps below exist to prevent those.

## Your organization's settings

Before anything else, read `references/org_config.md`. It gives your organization's name and short
name, where partner folders live, the name of the partner notes file, and the name and location of the
capabilities file. In this skill, "your organization" means the organization named there; use its short
name in briefings (for example in the team-fit column and "copy held by <short name>"). If a setting
still says TODO, ask the person for it once; never save a file to a location you could not confirm.

## Step 1: Collect the inputs

You need:

1. Partner name, and website if known
2. Country where the program would be implemented
3. Subject of the opportunity
4. Your organization's expected role (prime or sub) and the partner's
5. Call date and who will be on it (optional)
6. Anything specific they want answered (optional)

Ask only for what the request did not already give. If the AskUserQuestion tool is available, use it:
put the closed questions (your organization's role, the partner's role) as multiple choice, and let the person
type free-text answers (names, country, subject) through the tool's "Other" option, or ask those in the
same chat message. If the tool is not available, ask everything in one message as a numbered list.

If the person is not around to answer (for example a scheduled or test run), proceed with what you have
and state your assumptions at the top of your reply.

## Step 2: Find the funding notice

The notice (NOFO, RFA, RFP, call for proposals) tells you what "fit" means: the funder, the priority
countries, the technical requirements, partner eligibility rules and the deadline.

1. If the person gave a link or attached the notice, use it.
2. Otherwise search their Outlook for it: the funder or program name, the country, the subject, words
   like "NOFO", "RFA", "solicitation", "call for proposals", and any opportunity number. Read the most
   likely thread and its attachment.
3. If you still cannot find it, ask the person to upload the notice or paste a link (use AskUserQuestion
   if available, with an option to continue without it). If they have none or are not around, continue,
   and write "Funding notice: not found; fit judged on country and subject only" in the header.

Do not put the notice's details into web searches beyond the funder's public program name. If the
notice came from your organization's email rather than a public link, its details are Internal: name it in the
INTERNAL section, and in the header write only the public program name.

## Step 3: Confirm the organization's identity

Search the web for the name plus country. Establish the legal name, headquarters city and country,
website, and any identifiers: US EIN (ProPublica), UEI (USAspending). Organizations with similar names
are common (for example "Hope Foundation" matches dozens of unrelated organizations), and
USAspending's name search returns all of them.

- If two different organizations plausibly match and you cannot tell which one is meant, stop and ask.
- Once identified, use the UEI or EIN for every later lookup, never the bare name.
- Check for other records of the same organization: a second UEI, "dba" (doing business as) names,
  former names, or a related company at the same address. Mention any you find; if you did not review
  one, say so.
- For organizations based outside the US, US government records usually use the name in the local
  official language, often shortened (for example "Association pour le Developpement Rural" may be
  recorded as "ASSOC POUR LE DEV RURAL"). Search USAspending, including subawards, with distinctive
  words from the local-language name, not only the English name or the acronym. Do the same on
  HigherGov and the audit clearinghouse. A non-US NGO with no
  prime awards often has subawards under US primes.
- List the look-alikes you ruled out in the briefing's ID line ("not to be confused with ...") when the
  confusion is likely.

## Step 4: Gather facts from each source

Read `references/sources.md` for exactly how to query each source (it includes a tested USAspending
lookup, the SAM.gov exclusions method and the audit clearinghouse search). Work through them in this
order:

1. **Partner website and published reports**: what they do (and how: do they deliver the service
   themselves, or train others to?), sectors, countries, leadership, funders, founding year. Read the
   About, Team/Leadership, Partners/Donors and Projects pages, and search their projects for the
   opportunity's country.
2. **ProPublica Nonprofit Explorer** (US-registered nonprofits only): latest two or three years of
   revenue, expenses and net assets, officers' names and titles. Some large faith-based organizations do
   not file a Form 990 with the IRS; say so rather than leaving a hole (and use their published annual
   report for size, labelled Self).
3. **Federal Audit Clearinghouse** (organizations that spent $750,000 or more of US federal funds in a
   year; $1,000,000 for fiscal years beginning on or after 1 October 2024): which years have single audits on file, and any findings (going concern, material weakness,
   significant deficiency, questioned costs). If recent years are missing, report it neutrally: the FAC
   shows only accepted submissions, so later audits may be pending.
4. **USAspending.gov**: US government awards to the UEI, by agency and fiscal year (last five fiscal
   years), the largest awards, awards with place of performance in the opportunity's country, and
   subawards. When you give a total, say what it covers ("prime awards" or "prime awards and
   subawards"). Totals come from the API, never from adding numbers by hand.
5. **SAM.gov exclusions and registration**: search the organization's name, acronym and UEI in the
   SAM.gov Exclusions index. Registration status needs a SAM.gov sign-in, so always look it up on
   HigherGov (a free site that copies SAM.gov data); if HigherGov has no record, try Sweetspot
   (sweetspot.so, another free copy). Report it labelled Third, with the words "not checked in
   SAM.gov". If neither site has a record, write "SAM.gov registration status: not checked (needs
   sign-in)". Never guess it. In the call questions, suggest asking the partner for its SAM.gov
   registration page before any teaming agreement.
6. **Your organization's Outlook and SharePoint** (via the Microsoft 365 connector): search mail for
   the name, acronym and website domain, and SharePoint for the name. Check the partner folders location
   in `references/org_config.md` for a subfolder named after the partner, and read its **partner notes
   file** if there is one (a short document staff keep there, named as in the settings file; it records context that is not in
   email, such as why a past collaboration ended). Read the most relevant threads in full, not only
   previews, up to about ten threads; prefer the most recent and the earliest.
7. **Optional**: third-party listings (DevelopmentAid, Devex, Candid/GuideStar, MIT Solve), news coverage
   of major events (for example terminations of US awards), and, only for non-US organizations, IATI
   (d-portal.org) for donor-published projects. Third-party listings are weaker than government records
   or the partner's own materials.

Keep a running list of every source you actually opened, with its URL or email date and subject. Only
sources you opened can be cited.

### Rules for what goes in

- **Label every source by type**:
  - Gov: government record, including ProPublica's IRS data and the audit clearinghouse
  - Self: the partner's own materials that the partner published or gave your organization to share (website,
    annual report, a capability statement kept in SharePoint; say "copy held by <short name>")
  - Third: third-party site or news
  - Internal: your organization's own email and files, and anything the partner sent you privately
    (concept notes, budgets, pricing, call times). Facts from these go in INTERNAL bullets.
- **Say no more than the source says.** If the source says "the funder dissolved", do not write "USAID
  was dissolved". Leave out anything you could not read yourself (a paywalled article, a search snippet,
  general knowledge you did not verify in a source). In particular:
  - A document you saw only by its file name supports only that it exists, not what it says (who was
    prime, what was agreed).
  - Write "not found on the website" only after reading every page of the relevant list (projects
    lists are often paginated).
  - Descriptions such as the type of an award, its end date or the activities a partner runs must
    appear in the source you opened, not be inferred from the amount or the title.
  - In INTERNAL bullets, attribute statements exactly as the email does: who said or proposed what.
    When an email describes or labels the partner (for example calls it a "preferred partner"), name
    the person who wrote that email, as its sender line shows. If you cannot tell who wrote it, write
    "an email in the thread '<subject>' (<date>)"; never guess a name.
  - Counts: give the number the source itself states. If you count items on a page yourself
    (countries, projects), write "the list shows N", count twice, and if the page states a different
    total, report both.
  - A dated news item, archive entry or post shows only that something was published on that date,
    not when an office opened or a program started.
- **Missing means "not found"**. If you looked and could not find something (founding year, staff size,
  a country list), write "not found" or "not stated", and cite where you looked. Never estimate.
- **Conflicts get flagged, not resolved silently.** If two sources disagree (a person's title, a
  program's size, a country list), state both with sources.
- **Dates on everything that changes**: fiscal year for money, "as of" for leadership pulled from a
  website.
- **No compensation.** Do not include salaries or compensation from Form 990s, for anyone.
- **Internal content stays internal.** Web searches may combine the partner's name with a country or
  sector, but never mention your organization's bid, its staff or anything from email (naming your
  organization is fine only when it is itself the organization being researched). In the briefing, start every bullet
  that uses an Internal source with "INTERNAL:", including Bottom line bullets and call questions.
  Header lines carry public facts only: call date, time and attendees, and an emailed funding notice,
  go in the INTERNAL section. The build script refuses to build if an Internal source leaks.
- **Responsiveness is relevant.** If your organization's email shows how the partner has worked with you
  (late inputs, slow replies, missed deadlines, or the opposite), report that record as INTERNAL with
  dates, factually and without quoting, and include any explanation the partner gave, attributed to
  the partner ("the partner said the email went to spam"), not stated as fact. If staff record
  the reason for a past problem in the partner notes file, report it, cited to that file.
- **Only include internal material about your organization's relationship with this partner.** Mailbox searches
  also return emails that merely mention the partner (for example a consultant listing a partner's staff
  as a reference, or a third party sharing a confidential report). Leave those out entirely. Be
  especially careful with anything marked confidential, "do not share", or about personnel or money
  owed. Relationship history that matters (a suspended collaboration, a dispute) goes in as INTERNAL,
  stated factually with its documented reason if one is written down, naming the colleague who knows
  more, and without quoting the email.

## Step 5: Write the briefing

Read `references/briefing_template.md` for the layout, section rules and a worked example. In short, the
body is one page with these sections, in this order:

1. Header: name, opportunity and roles, funding notice (or "not found"), ID line (HQ, EIN, UEI,
   website), date prepared
2. Bottom line: three bullets on fit for this opportunity, red flags, and the biggest gaps
3. Profile: founded, HQ, countries, sectors, what they actually deliver, size (revenue, staff if found)
4. Leadership: names and titles, with "as of" source
5. Funding and track record: US government totals and trend, major other donors, and specifically
   experience in the opportunity's country and subject
6. Compliance flags: SAM.gov exclusions, registration status, audits on file and findings, other public
   red flags
7. What we already know (INTERNAL)
8. Questions for the call: three to five, each one tied to a gap or flag stated above

Team fit goes on page 2 (Step 5b). Sources go on the last page, numbered, each with its label.

Write for a busy manager: short bullets, no jargon, numbers rounded sensibly ($33.0M, not
$33,000,000.00) but faithful to the source. Spell out every acronym the first time it appears, as a
source spells it out (well-known ones such as USAID, USDA and UN excepted); if no source you opened
expands it, write "(not expanded in the source)". Every bullet ends with its source number(s), like [3] or
[2,5], including "not found" bullets (cite where you looked) and the header ID line. Questions for the
call need no marker, since each one points back to a cited gap or flag above. Judgments in the
Bottom line are allowed but must be visibly grounded in cited facts.

## Step 5b: Team fit (page 2)

Page 2 gives staff soft ideas on how your organization and the partner could complement each other to form the
strongest team for this opportunity. These are thoughts for discussion, never recommendations. The whole
page is INTERNAL: it reveals your organization's strategy.

1. Read your organization's capabilities file, named and located in `references/org_config.md` (find
   it with a SharePoint search for its file name). Note its last-modified date. If you cannot find or
   open it, say so in the reply and write "capabilities file not found" in your organization's column; never fill it from memory or
   the web. Label it Internal. Do not copy its indirect cost rate into the briefing.
2. If you have the funding notice, read only the parts that define fit: eligibility (including partner
   or local-organization requirements), priority countries or regions, technical priorities, and the
   evaluation criteria. Skip budget templates and boilerplate.
3. Build a comparison table with these rows, each cell short and cited: Sectors relevant to the notice;
   Geography (where each has worked or is registered, at the level the capabilities file gives); Donor
   and compliance experience (for example USG rules, prime or sub); Languages; Local presence and
   networks; Populations served. Columns: Dimension, <short name>, <Partner>, Complement or gap. Every cell
   except the Dimension column carries source markers, including each Complement or gap cell, which
   cites the facts it rests on (for example "Complement: partner covers agriculture [1,8]"). The build
   script refuses to build if a cell has none.
4. Only if you have the funding notice, add 2 to 4 "ideas to discuss": concrete ways the two could
   split the work or combine strengths against the notice's requirements (for example who leads which
   component or region). Phrase them as options ("could", "one option is"), each citing facts about both
   organizations and the notice.
5. Only if you have the funding notice, add 1 or 2 "watch-outs": overlaps, gaps neither fills, risks the
   partner brings (for example a responsiveness record or an audit finding), or signs the partner may be
   competing for the same award.
6. Without a funding notice, page 2 is the table only, with the note "Funding notice not found: table
   only", and the table keeps only the rows that show a real complement or gap. Drop rows where both
   sides are the same or the point is obvious (for example both work in French). If no row is left,
   leave the table out and set the note to "Funding notice not found. No clear complement or gap
   found" with the markers of the sources you compared.

Do not invent capabilities for either side: if something is not in a source, it is not in the table.
Page 2 has the same one-page limit and the same no-shrinking rule as page 1.

## Step 6: Build the Word file and check the length

Write the content as JSON (format in `references/briefing_template.md`), with "org" set to your
organization's short name, and run:

```bash
python3 scripts/build_briefing.py briefing.json "<Partner> partner briefing <YYYY-MM-DD>.docx"
```

If the script prints `"built": false`, it lists errors (an Internal source cited outside an
INTERNAL bullet or in a header line, a bullet without a source marker, a marker with no matching
source). Fix the JSON and rerun; do not work around the check.

The script prints `body_pages` (page 1) and `team_fit_pages` (page 2). Each must be 1. If it is 2, cut words and rebuild. Do not reduce the font
size or margins; readability matters more than one more fact. Cut in this order: extra Profile detail,
extra awards, extra leadership names, points repeated between the Bottom line and other sections. Never
cut the founding year, a compliance flag, a conflict between sources, or a relationship fact from the
internal section.

## Step 7: Check the work before delivering

Go through the briefing line by line:

- Every number and name appears in the source you cited for it, worded no more strongly (re-open the
  source if unsure).
- Every bullet has a source marker.
- Every item from your organization's email or files, including what the partner sent privately, starts with
  "INTERNAL:", and no header line carries internal facts (the build script also checks this).
- Every "who said or proposed what" in INTERNAL bullets matches the email, and any label or opinion
  about the partner names its sender.
- Every count matches its source, and every acronym is spelled out on first use.
- Every team-fit cell, including Complement or gap, has a source marker.
- No compensation figures anywhere.
- None of your web searches mentioned your organization, the bid or internal content.
- "Not found" is used where you found nothing, rather than a guess.

Fix anything that fails, rebuild, then deliver.

## Step 8: Deliver

1. Save the Word file to the partner folders location in `references/org_config.md`, in
   <partner folder>. Use the existing partner folder if there is one (match by name or acronym);
   otherwise create one named after the partner. If the person said not to save, or this is a test run,
   skip this step. If the upload fails (the Microsoft 365 connection may be read-only), say so and ask
   the person to save the file there themselves.
2. Also publish the same content as a Claude document so colleagues can read and comment on it in the
   browser: load the docs skill (or the Claude Docs guide) first and follow it. Skip this in a test run.
3. Send the Word file to the person in the conversation.
4. Reply with two or three sentences: the bottom line, and anything you could not check (for example
   SAM.gov registration needing a sign-in). Do not repeat the briefing's content.
