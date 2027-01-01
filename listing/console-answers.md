# Wayward – Play Console answers (launch 1.1.2, 4 books, shop + rewarded ads)

Updated 09-10-2026 (launch-chat). Supersedes the v1.0.0 answers (free, no ads, no IAP).
Status per section: SAVED = in Play Console now; WL5 = waits for Manuel's yes (board item WL5).

## Store listing (SAVED)
- Default language English (United Kingdom) en-GB; translation Dutch nl-NL.
- en-GB: title `Wayward: Choose Your Path` · short `Illustrated gamebooks: every choice turns the page. Find every ending.` · full = full-en.txt (28-12: nine books, goes live with 1.7.0; the eight-book text belongs to 1.6.0, commit f92011b, the seven-book text to 1.5.1, commit 42b4cd9)
- nl-NL: title `Wayward: Kies je eigen pad` · short `Geïllustreerde spelboeken: elke keuze is een bladzijde. Vind elk einde.` · full = full-nl.txt (28-12: nine books, goes live with 1.7.0; the eight-book text belongs to 1.6.0, commit f92011b, the seven-book text to 1.5.1, commit 42b4cd9)
- Graphics (Manuel uploads, files in Documents\Wayward-store): icon 512 (graphics/store-icon-512 = outputs store/icon-512.png), feature graphic 1024x500,
  phone screenshots store/en/phone-2..7 now; phone-1 (library) and phone-8 (shop) after the T28 header fix.
- Category Games > Adventure (SAVED). Contact email studio.wayward01@gmail.com (SAVED 09-10 20:20; "Save and publish" opens a second confirm dialog "Publish change on Google Play?" that must also be confirmed). No website, no phone.
- Developer account: name "Gast Studio" (SAVED 09-10, was MBTIcomics). Public developer email → studio.wayward01@gmail.com: code sent 09-10, Manuel enters it (Verify + Save changes).

## App content
- Privacy policy: https://manuelgast.github.io/wayward/privacy/ (public website since 29-12-2026, set in Play Console the same day; the app links to it from 1.7.0). Same text as listing/privacy/wayward-privacy-v2.html. Until then: https://claude.ai/artifact/HCNZWpqhHH49A9dEmQw7t6.
- Ads: Yes, the app contains ads (SAVED).
- Advertising ID: Yes; purposes Analytics, Advertising or marketing, Fraud prevention (SAVED).
- Government apps: No. Financial features: none. Health: none (all SAVED).
- App access / sign-in details (SAVED 09-10): "Yes, part of the app is restricted" (payments). One entry "Reviewer access (promo code, no login)", no username/password,
  "full access incl. paid content" ticked, partner-device testing switched off (keeps the single-use code for the human reviewer).
  Code = 1 of the 5 codes of promotion "Google review - Wayward Pass lifetime" (ID 131422090, valid 9 Oct 2026 21:00 – 8 Oct 2027).
  Codes are single-use: before each later update review, put a fresh code from that promotion in the instructions.
  Instructions text:
  > Wayward has no login. Every book can be read free up to its free endings; after that a book is unlocked by an in-app purchase.
  > To review all content: redeem this promo code in the Play Store app (profile > Payments & subscriptions > Redeem code): <CODE>.
  > It grants the Wayward Pass (lifetime), which unlocks all four books. Then open Wayward; if needed tap Restore purchases in the shop (bag icon).
  > Rewarded ads only play after tapping "Watch an ad" in the shop.
- Target audience (SAVED 09-10): 13–15, 16–17, 18+ (under 9 is blocked by the ESRB 10+ rating; Console skipped the appeal-to-children step).
- Content rating / IARC (WL5: starts with accepting the IARC terms). Email studio.wayward01@gmail.com. Category: Game.
  Checked against all 4 books' EN text (09-10):
  - Violence: none (peril only: falls, fire, a volcano; nobody is hurt on the page).
  - Fear: mild, fantasy (dark caves, eyes in the dark, a drowned lighthouse, eerie music) → mild scary elements, no horror/gore.
  - Sexuality: none (two kisses on the cheek / head as thanks).
  - Language: none.
  - Controlled substances: references only — an adult character smokes a pipe (Book III), beer and rum are mentioned (Book IV). Not shown in a positive way, not usable by the player.
  - Crude humour: none. Gambling: none (no real or simulated gambling, no loot boxes).
  - User interaction / UGC: no. Shares location with other users: no. Unrestricted internet: no.
  - Digital purchases: yes (in-app purchases: books, Wayward Pass).
  - Checked again 28-12 for Book IX and letter 9 (1.7.0): people die of cholera in London in 1854, among them a baby, and about thirty people drown with the Vasa. Told soberly, no gore, no violence between people; beer is mentioned. The answers above stay the same.
  - Expected: PEGI 7 or 12 (substance references can lift PEGI), ESRB Everyone/Teen; review the result before saving.
- Data safety (SAVED 09-10, final; all 11 dashboard setup tasks complete):
  collected AND shared (AdMob): approximate location, app interactions, crash logs, diagnostics, device or other IDs — purposes advertising, analytics, fraud prevention;
  collected only: purchase history (app functionality); encrypted in transit: yes; no accounts; deletion request: no (nothing stored server-side by us).

- Age signals (from 1.7.1, Android only): the app uses the Play Age Signals API (library `com.google.android.play:age-signals`, 0.0.6).
  Why: California (AB 1043, for apps downloaded before 2027 from 1 July 2027) and Brazil (Digital ECA) want an app to ask the store for the age range when it starts, both since January 2027; in Texas Google Play already verifies ages. Alabama is expected mid-2027. Google's list: developer.android.com/distribute/age-appropriate-experiences/regional-protections
  What it does: 2 seconds after the start the app asks Google Play whether such a law applies to this reader. No law: nothing more is asked. Law: under 13 gets child-directed ads
  (content rating G), 13 to 17 and "age not known" get no personal ads (content rating PG). 18 and over: nothing changes. The stories never change.
  Kept on the phone: one word (`child` or `minor`), never the age range. Nothing is sent to us. Each ad request carries Google's own "child" or "under age of consent" mark.
  Data safety: no change, the library collects nothing and the app sends no age anywhere. Google's terms allow the signal only for age-appropriate experiences that the law asks for, never for analytics or marketing: keep it that way.
  Before 1.7.1 goes public: the new privacy text (listing/privacy/wayward-privacy-v3.html) has to be on the website.
  iPhone: Apple has its own API for this (Declared Age Range); not built yet.

## Products (ACTIVE since 09-10: 13 one-time products with purchase option `buy` + pass_monthly base plan; Books V to VIII added later)
- Book IX made and ACTIVE since 29-12-2026 (Manuel's yes of that day): book_water (base 1.65, NL €1.99), book_water_b (1.23, NL €1.49), book_water_c (0.82, NL €0.99), 174 countries, option `buy`, same texts as the other books.
- App Store Connect: Books I to VII and the Pass were submitted with 1.5.0 (07-11); the three products of Book VIII are ready there as drafts (for 1.6); Book IX still to make before an iPhone version with it is submitted.
- book_mountain, book_sea, book_stardust, book_ash: base 1.65 EUR excl. VAT (NL €1.99)
- book_*_b ("from 6 endings"): base 1.23 (NL €1.49) · book_*_c ("from 12 endings"): base 0.82 (NL €0.99)
- pass_lifetime: base 16.53 (NL €19.99) · subscription pass_monthly, base plan `monthly`: base 4.13 (NL €4.99)
- Purchase option id `buy` on every one-time product. Promo code for the reviewer: 1 × pass_lifetime (WL5).

## Release
- Play App Signing: Google-managed key; upload key = wayward-upload-key.jks.
- Internal testing track: 1.1.2 (7) uploaded by Manuel 09-10 (51 MB). 1.1.3 (8) = same content, 44.7 MB (unused pictures left out at build time).
- Production is unlocked (old MBTIcomics account: no 12-tester closed-test rule). Flow: final AAB to internal testing → phone test (testlijst-interne-test.md)
  → Promote release → Production (countries, release notes) → Send for review in Publishing overview (Manuel's click). Plan: submit Mon 12 Oct, live ~Fri 16 Oct.
  Suggested: Managed publishing on, so the approved app only goes live when Manuel presses Publish (needs his yes).
- Release notes: see launch-4books/release-notes.txt.
