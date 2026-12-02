---
name: japan-app-store-insights
description: Research and draft Japanese App Store metadata and screenshot copy for an iOS app targeting Japan. Use when localizing a listing for Japan or auditing Japanese keyword choices, script variants, and competitor positioning; includes an evidence log and validation limits.
---

# Japan App Store Insights

Produce Japanese listing recommendations grounded in the shipped app and observed storefront evidence. Translation is one input; search intent and product fit need separate review. This skill drafts recommendations and does not itself authorize changing live metadata.

## Inputs and output

Gather the app's current title, subtitle, keyword field, screenshots, supported languages, actual features, target users, and any dated Japan keyword or acquisition data. If Japanese product support is limited, state that plainly and avoid promising a Japanese experience the app does not provide.

Deliver a candidate-term table, draft metadata, screenshot recommendations, and an observation log. Leave missing volume, rank, or conversion figures unknown. Do not invent market data or imply that the draft has been tested.

## Research the Japan storefront

1. Start from the problems the app solves. For a yen converter, candidate terms might include `円換算`, `為替レート`, `通貨換算`, and `両替`. These are seed ideas, not measured opportunities; exclude any term that implies functionality the app lacks.
2. Consider kanji, hiragana, katakana, common abbreviations, and Latin spellings where they plausibly express the same intent. Have a fluent Japanese reviewer assess naturalness and meaning.
3. Search the Japan storefront (`jp`). Record the exact query, date, device or tool, storefront, and result context. Confirm the country setting rather than relying on Japanese interface language alone.
4. Save autocomplete suggestions as candidate wording, not proof of volume. Their presence does not establish popularity, and absence does not establish no demand.
5. Compare a small relevant set of competing listings. Record app links, title, subtitle, first screenshots, and observed positioning. A competitor's word choice does not prove that word caused its rank or conversion.

Suggested research table:

| Candidate | Script or variant | Intended meaning | Observed source and date | Volume / rank, if measured | Product fit | Decision |
| --- | --- | --- | --- | --- | --- | --- |

## Handle Japanese variants explicitly

Preserve the original text in the research log. Useful comparisons include `写真` and `しゃしん`, `スクリーンショット` and `スクショ`, or `カメラ` and `ｶﾒﾗ`. They may differ in naturalness, intent, and measured demand.

NFC can reconcile canonically equivalent encodings, such as composed and decomposed voiced kana. NFKC also folds compatibility forms, including many width variants. Neither operation translates kanji readings or generally equates hiragana with katakana. Use normalization for an explicit comparison purpose while retaining the raw data; do not silently merge tracked keywords or overwrite supplied text.

Apple's cited guidance does not establish how Japanese compounds are split for matching or whether width and script variants receive equivalent search treatment. An ASO tool's tokenizer is evidence about that tool, not Apple's algorithm. Treat variant equivalence and compound splitting as open hypotheses.

## Draft the fields

Apple's [product-page guidance](https://developer.apple.com/app-store/product-page/) sets 30-character limits for the app name and subtitle. Keep the brand recognizable, describe a real use case, and use natural Japanese instead of a list of terms. Do not assign precise ranking weights to fields without evidence.

The same guidance describes a 100-character keyword field, comma-separated terms, and spaces permitted within phrases. Use ordinary commas between entries. Avoid duplicate terms, irrelevant words, and competitor names. Review overlap across visible fields and keywords to spend the budget efficiently, without promising a particular indexing effect.

**Japanese validation caveat:** Apple's [App Store Connect reference](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information) instead specifies a 100-byte keyword budget and entries longer than two characters. These published descriptions conflict on the budget and do not settle Japanese edge cases. Show both character and UTF-8 byte counts for a candidate field, flag short entries, and ask the owner to validate the exact Japanese text in App Store Connect before submission. Do not claim one Japanese character always consumes one accepted unit, or that two-character words are either definitely accepted or definitely ignored. Successful validation alone does not prove search indexing.

Use the [Japanese product-page guidance](https://developer.apple.com/jp/app-store/product-page/) when discussing these rules with a Japanese reviewer.

## Screenshots and timing

Use actual product screens and captions that the intended audience can understand. Explain one concrete benefit per image and preview text on the target phone sizes. Have the reviewer check line breaks, glyph rendering, punctuation, and whether captions match the Japanese UI. Avoid assuming a single visual style works for all Japanese users or app categories.

Seasonal ideas are hypotheses. April's school and fiscal-year transitions, Golden Week, Obon, or New Year may be relevant to some apps. Connect any proposed campaign to a real user need and dated product data; verify the year's dates and allow for review and rollout. Do not promise a seasonal traffic spike or a fixed review turnaround.

## Measure what changed

Save the exact fields, screenshots, version, storefront, and release date. Select terms and a comparison window before changing metadata. Record promotions, acquisition changes, and releases that could affect results.

If comparing combined and separated keyword forms across versions, label the result observational: time, competitor changes, and other metadata can explain ranking shifts. Do not describe it as a randomized experiment. Use Apple's [product page optimization](https://developer.apple.com/app-store/product-page-optimization/) for supported creative tests; it is not a title, subtitle, or keyword-field A/B test.

```text
App / version / Japan storefront:
Observation dates and data sources:
Original term spellings and candidate decisions:
Draft title / subtitle / keyword field:
Character counts / keyword UTF-8 bytes / validation questions:
Reviewer feedback and unresolved language questions:
Screenshot changes and product-language support:
Release date, if approved:
Tracked terms and comparison window:
Rank and conversion observations, with sources:
Promotions or other changes:
Findings, limits, and next test:
```

## References

Official field and testing guidance checked 2026-12-02. Research workflow, variant comparisons, and seasonal suggestions are recommendations to investigate, not Apple ranking rules or demonstrated results.

- [Apple: creating your product page](https://developer.apple.com/app-store/product-page/)
- [Apple: Japanese product-page guidance](https://developer.apple.com/jp/app-store/product-page/)
- [Apple: platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information)
- [Apple: product page optimization](https://developer.apple.com/app-store/product-page-optimization/)

Last reviewed: 2026-12-02
