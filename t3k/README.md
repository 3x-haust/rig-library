# TONE3000 map

`map.json` links RIG gear ids to tones on [TONE3000](https://www.tone3000.com), so the app can load a real NAM capture or IR by default instead of the DSP approximation.

It holds **references only**: tone ids, titles, creator names and links. It never holds model files, and RIG never stores, mirrors or redistributes them. A file is fetched from TONE3000 only when a signed-in user asks for it, using that user's own token.

## Status

The skeleton is done, but no tones are filled in yet.

- `gear` lists every RIG gear id: 526 pedals from `catalog.json`, plus 111 amps and 33 cabs from `incoming/` on `feat/more-gear`. Each entry has its TONE3000 gear type, short title queries for matching, the pedal's knob params (used as keys in `settings`), a `priority` (1 to 35, for the popular pedals to curate first) and an empty `tones` list.
- `toneFields` describes each field of a tone entry.

The tones are empty on purpose. TONE3000's terms do not allow a script or agent to collect them, so a person picks them (see "Filling the map" below).

## What the terms allow

Sources read on 2026-12-07: [Terms of Service](https://www.tone3000.com/terms) (effective 2025-03-12), [API Terms](https://www.tone3000.com/api/terms) (effective 2026-11-17), the [API docs](https://www.tone3000.com/api) including Commercial Terms and Design Requirements, the [Tone Sharing Policy](https://www.tone3000.com/guides/tone-sharing-guidelines#tone-sharing-policy) and [robots.txt](https://www.tone3000.com/robots.txt).

**Automated discovery is not allowed.** robots.txt allows almost every path, but the Terms of Service forbid crawling the catalog:

> You may not use automated tools, scripts, bots, or other means to systematically download, scrape, or extract large quantities of tones, data, or content from our platform

> You may not engage in data mining, harvesting, or systematic extraction of our content or user data

> You may not use any means to access our service in a way that exceeds normal human browsing patterns

The API Terms say:

> Do not bulk download, scrape, mirror, or cache the TONE3000 catalog. Only download models when a user requests them.

> [The license does not allow you to] use the API or its content to build a competing tone platform or catalog.

Matching around 670 gear items to tones by script, whether through the website, the search pages, a search engine or the API, is "systematic extraction". Doing it slowly, at a human pace, does not change that. None of the entries in this map were collected that way.

**Search is not part of the free tier.**

> Independent integrations use the OAuth prompt flows (select_tone and load_tone) and bounded list endpoints (favorited, downloaded, created, trending and latest)

`/tones/search` is "heavily rate-limited by default". `trending` and `latest` return only 10 tones each, so they cannot help with matching.

**Files cannot be redistributed.**

> Do not redistribute, republish, or make catalog content available outside your integration. This includes hosting tones on your own servers, sharing them through other platforms, or distributing them to users who did not request them through the API.

> Deliver content on a per-user, authenticated basis. Do not preload catalog content onto devices or bundle it with your product without written permission from TONE3000.

**Credit must be kept.**

> Do not strip, hide, or alter creator names, tone metadata, or license information.

> Each tone carries a license chosen by its creator (e.g. T3K, CC BY, CC BY-NC) … Your application must respect and preserve these licenses, including attribution where required.

**What follows for this repo**

- A short list of tone ids, titles, creator names and links, picked by hand, is a set of references that the integration loads through `load_tone`. The API docs describe this case: load_tone is "Ideal for applications where the TONE3000 tone ID is known in advance."
- This repo stores no files, no download counts, no descriptions and no copies of tone pages. Every tone entry keeps the creator's name, a link to the creator and the licence.
- Once the list grows to hundreds of entries, ask support@tone3000.com to confirm that a public default-tone list is fine.

## Filling the map

A person picks every tone. The tool may help, but the person decides.

1. **Favourite while browsing.** The curator (the repo owner) browses tone3000.com normally and favourites the best capture of each piece of gear. Start with `priority` 1 to 35. Prefer, in this order:
   - the exact model in the title
   - gear type pedal or amp
   - A2 architecture
   - a calibrated model
   - many downloads and favourites
   - several knob settings in one tone, for example "Gain 3 / 6 / 9"
2. **Match against your own favourites.** In a curator view inside RIG, the app reads `GET /api/v1/tones/favorited?gear=<t3kGear>&page_size=100`, all pages, with the curator's token. This is an allowed bounded endpoint, and it only reads that user's own list. The app matches the titles locally against `queries` and suggests an entry for each gear id. When a model name holds a knob value ("Gain 6", "Drive 3 Tone 7"), the app parses it into `settings`, using the pedal's `knobs`.
3. **Confirm and export.** The curator confirms each suggestion and sets `confidence`. The app exports a tones-only JSON, which is merged into `map.json` and committed with `pickedBy` and `pickedAt`.

The `select_tone` flow with `gears=pedal` (or `amp` / `cab`), `architecture=2` and `calibrated=true` also works for picking a tone directly, one block at a time.

## Integration in the app

1. **Sign in once.** The first time the user turns on real captures, the app starts the OAuth PKCE flow with the publishable key (`client_id`). The flow is `prompt=load_tone` with the `tone_id` of the block they chose, plus `gears`, `architecture=2` and `menubar=true`. The callback returns `code` and `tone_id`. The app exchanges the code for tokens and keeps them in this browser only. The secret key is never used.
2. **Load captures by default.** When a block for a mapped gear id is added or opened, the app takes `tones[0]` and calls `GET /api/v1/models?tone_id=…` with the user's token. It then downloads the chosen model's `model_url` into memory for that user only, and does not store a shared cache. This counts as "the user requests it", because the user turned real captures on and added the block. If the tone is unavailable, the app runs `load_tone` again, and TONE3000 lets the user choose a replacement. When no tone is mapped, or the user is signed out, the app keeps the DSP fallback.
3. **Turn knobs into models.** When a tone's `models[]` has `settings`, the app treats them as points in knob space. On every knob change, it picks the nearest model, using Euclidean distance over the knobs listed in `settings` and skipping the others. It cross-fades for about 30 ms when the model changes. Knobs not covered by `settings` (usually `level`) stay as DSP gain after the model.
4. **Show credit and branding.**
   - Each block shows the T3K mark, the tone title, the creator name linked to their page, and a model selector.
   - The full TONE3000 logo appears at the entry point, with "Powered by TONE3000" and a link to https://www.tone3000.com.
   - All of this follows the [Design Requirements](https://www.tone3000.com/api#design-requirements) and [Cross-Promotion](https://www.tone3000.com/api#cross-promotion) guidelines.
5. **Open question.** The free tier lists the prompt flows and the bounded list endpoints, but not calling `GET /models?tone_id=` directly for a tone id the app already knows. Ask support@tone3000.com to confirm. Until they reply, the safe path is one `load_tone` call per tone the first time it is used, then reuse of the user's token.

## Credit

Every tone listed here belongs to its creator on TONE3000. Each entry links to the creator's profile (`creatorUrl`) and keeps the licence they chose. RIG only points at their work.
