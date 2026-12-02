---
name: google-play-aso-seo
description: Draft and audit Google Play listing text and assets for an Android launch or listing refresh, including localization and a basic conversion-testing plan. Covers title, short and full descriptions, graphics, category, and tags; use google-play-listing-experiments for detailed experiment design and result interpretation.
---

# Google Play ASO & SEO

Prepare clear, accurate Google Play metadata and assets. Google Play considers app descriptions in search and has no dedicated keyword field. It also offers store listing experiments. Draft recommendations first; using this skill does not itself authorize publishing changes.

## Key differences from iOS App Store

| Element | iOS App Store | Google Play |
|---|---|---|
| **Title** | 30 chars | 30 chars |
| **Subtitle** | 30 chars | N/A (no subtitle field) |
| **Short description** | N/A | Up to 80 chars; appears on the detail page and other surfaces |
| **Description** | Up to 4,000 chars | Up to 4,000 chars; considered in search |
| **Keyword field** | Dedicated field; validate localized limits in App Store Connect | **No dedicated keyword field** |
| **Developer name** | Indexed | Indexed |
| **Screenshots** | Up to 10 per device | Up to 8 per device |
| **Feature graphic** | N/A | Required asset; check current preview-asset specifications |
| **A/B testing** | Icons, screenshots, and app previews via Product Page Optimization | Store listing experiments in Play Console |
| **Localization** | Multiple languages | Multiple languages + custom store listings per country/audience |

**Sources:** [Google Play listing setup](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en), [preview assets](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en), and [Apple product page optimization](https://developer.apple.com/app-store/product-page-optimization/). For Japanese iOS keyword limits, see the validation caveat in [Japan App Store Insights](../japan-app-store-insights/SKILL.md).

## The core principle

**Describe the product in the language its audience uses.** Google says titles, developer names, and descriptions are among its [search factors](https://support.google.com/googleplay/android-developer/answer/9042516?hl=en). This is not a guarantee that every word is indexed or has a fixed ranking weight.

- ✓ Use natural language, not keyword stuffing
- ✓ Include your target keywords organically in sentences
- ✓ Write for humans first, search second
- ✗ Don't list keywords ("dog, cat, pet, puppy, kitten...")
- ✗ Don't make false or exaggerated claims ("#1 app", "best app ever")

Google's [metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en) prohibits misleading, irrelevant, and excessive metadata. Do not use keyword lists or repetition to manipulate discovery.

## Step-by-step ASO for Google Play

### 1. Research keywords

**Tools:**
- **Google Play Console Search Terms report:** shows what users searched before installing your app (requires existing app with installs)
- **Google Keyword Planner**: web-search demand can suggest topics, but it is not a measurement of Play Store search volume
- **Third-party ASO tools:** App Radar, Sensor Tower, Mobile Action, AppTweak (paid, some have free tiers)
- **Competitor analysis:** search for top competitors, read their descriptions, note which keywords they rank for

**What to look for:**
- Search volume (how many people search this term)
- Competition (how many apps rank for it, and how strong are they)
- Relevance (does this term actually describe your app's core function?)

**Output:** A list of 10–20 primary keywords, ranked by importance/relevance.

### 2. Title (30 characters)

**Format:** `[App Name] - [Main Benefit or Category]`

**Illustrative titles:**

- "TrailNote - Hiking Journal"
- "QuietPause - Meditation"
- "HabitSeed - Daily Habits"

**Rules:**
- Must include your brand/app name
- Can include 1-2 high-value keywords
- Keep it clear and scannable (users see this in search results)
- Avoid emoji and repeated special characters; use all caps only when it is part of the brand name, as allowed by the metadata policy

### 3. Short description (80 characters)

**Purpose:** A brief summary on the app detail page; it may also appear on other Play surfaces.

**Format:** One clear sentence about what the app does or who it's for.

**Illustrative examples, only if the features exist:**

- "Save hiking routes and keep a private trail journal"
- "Guided meditation and breathing exercises for a short daily pause"
- "Set daily habits and review your progress"

**Rules:**
- Must be no more than 80 characters
- Front-load the main benefit or use case
- Include 1-2 top keywords if they fit naturally

### 4. Full description (up to 4,000 characters)

**Structure (recommended):**
1. **Opening:** State the main benefit first; preview where text truncates on the actual store surface
2. **What it does:** Core features and benefits (use your top keywords here)
3. **Who it's for:** Target audience, use cases
4. **Key features:** Bullet list of 5–10 main features (keywords in each bullet)
5. **Social proof:** "Join X million users" / awards / press mentions (if you have them)
6. **Call to action:** "Download now" / "Try it free"

**Keyword usage:**
- Use relevant terms where they make the features clearer; do not target a fixed keyword density or repetition count
- Use synonyms and related terms (e.g., "run," "running," "runner," "jog")
- Use specific phrases that match actual functionality, such as "guided meditation for beginners"

**Illustrative opening (use only features the app actually has):**

```text
Make space for a short pause with guided meditation and breathing exercises.

Choose a session length, follow the guide, and save sessions you want to revisit.
```

**What to avoid:**
- Keyword stuffing ("meditation meditate mindfulness calm relax sleep...")
- False claims ("100% guaranteed to cure insomnia")
- Ranking claims ("#1 app" without proof, "best app ever")
- Irrelevant keywords
- Excessive capitalization or punctuation

### 5. Developer name

**Indexed for search:** Your developer name appears in search results and is indexed.

**Choose wisely:**
- Use a recognizable brand name if you have one
- Avoid generic names ("App Developer LLC")
- Keep it consistent across all your apps

Check the account settings and current verification requirements before proposing an account-level change.

### 6. Feature graphic (1024x500, required)

**Purpose:** A preview asset used on supported Play surfaces; placement can vary. Check the current [asset requirements](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en) before exporting graphics.

**Design tips:**
- Show the app's main benefit or UI
- Keep text large and readable (mobile screens are small)
- Use your brand colors
- No excessive text (max 1 headline + 1 tagline)
- Must be exactly 1024x500 (enforced)

**File formats:** JPEG or 24-bit PNG (no alpha channel).

**Localization:** You can upload different feature graphics per language.

### 7. Screenshots (up to 8 per device type)

**Sizes:** Follow the current preview-asset requirements for each supported device type, including aspect ratio and dimension constraints. Check the Console validation before submission.

**Best practices:**
- Prioritize clear opening screenshots; use additional slots when they explain another useful feature
- Show real UI, not just marketing graphics
- Add captions explaining each screen ("Track your progress," "Set daily goals")
- Highlight key features in order of importance
- Localize screenshots if your app's UI is localized

### 8. Promotional video (optional)

**YouTube preview video** that may autoplay muted, depending on the device, settings, and Play surface.

**Requirements:**
- Public or unlisted YouTube video
- Ads disabled, embeddable, and not age-restricted

**Recommendation:** Keep it concise and prioritize actual app usage. Check the preview-asset guidance for the surfaces and device types you support.

**Tips:**
- Show the core feature in the first 10 seconds
- Assume users watch with sound off (add captions)
- Update it when major features change

### 9. App category & tags

**Primary category:** Choose the one that best fits your app (Games, Business, Education, Health & Fitness, etc.)

**Tags:** Select up to five relevant tags in Play Console. Suggested tags are available, and you can choose others that accurately reflect the product. See [category and tag guidance](https://support.google.com/googleplay/android-developer/answer/9859673?hl=en).

### 10. Content rating (required)

**Complete the content rating questionnaire** in Play Console. This determines your app's age rating (Everyone, Teen, Mature 17+, etc.).

**Important:**
- Answer honestly (misrepresenting content can result in removal)
- Match the rating and audience declarations to the actual product; do not choose them to chase visibility

### 11. Store listing experiments (A/B testing)

Start with the asset most likely to be limiting understanding or conversion. Write a hypothesis, then use the eligible listing's experiment setup in Play Console. Record the target metric, confidence level, minimum detectable effect, and traffic allocation before starting. Check current limits instead of assuming a fixed number of variants.

Google recommends at least one full week to cover weekday and weekend traffic. A week does **not** guarantee significance, and 30 days is not a universal maximum. Required data depends on traffic, sensitivity, and uncertainty. Use the Console's estimate and result guidance.

For the full planning workflow, low-traffic choices, stopping rules, result interpretation, and log template, use [Google Play Listing Experiments](../google-play-listing-experiments/SKILL.md).

### 12. Custom store listings (advanced)

**Create different listings for different audiences** (e.g., US vs India, gamers vs casual users).

**Use cases:**
- Country-specific messaging ("Available across Europe" vs "Available in India")
- Audience-specific features ("For serious runners" vs "For fitness beginners")
- Different languages without full localization

**How it works:**
- Create a custom store listing in Play Console
- Choose supported targeting, such as country or a custom URL; verify the options in [custom listing guidance](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en)
- Each listing has its own icon, graphics, screenshots, and text
- Check targeting separately from translation; country and language are different dimensions

### 13. Localization

**Translate your store listing** for each target market.

**What to localize:**
- Title
- Short description
- Full description
- Screenshots (if your app's UI is localized)
- Feature graphic
- Promotional video (if you have one)

Check the current language list in Play Console before planning localization coverage.

**Tip:** Hire a native speaker or use professional translation (not Google Translate) for quality.

### 14. Track performance

**Play Console metrics to monitor:**
- **Store listing visitors:** How many people view your listing
- **Install conversion rate:** Visitors who install / total visitors
- **Install rate by acquisition source:** Organic search vs Google Ads vs other
- **Search terms report:** What users searched before installing

**External tools:**
- Google Search Console (if you have a website that links to your app)
- Third-party ASO tools (App Radar, Sensor Tower, AppTweak)

**What to optimize:**
- Low conversion rate (visitors → installs): improve icon, screenshots, description
- Low search visibility: investigate relevance, availability, competition, and product quality before changing copy
- High uninstall rate: investigate product quality and whether the listing sets accurate expectations

## Discovery: evidence and limits

Google's [discovery and ranking explanation](https://support.google.com/googleplay/android-developer/answer/9958766?hl=en) describes relevance, quality, user feedback, and surface-dependent ranking. Search results depend strongly on query relevance; top charts emphasize popularity. Graphics are part of the product information and pre-install experience, so do not declare them irrelevant to discovery.

The documentation does not provide a universal rating threshold, keyword weight, update-frequency bonus, or guaranteed localization lift. Treat those as hypotheses requiring evidence. Distinguish search visibility from listing conversion and measure both before attributing a change to metadata.

## Policy pitfalls (what NOT to do)

**Google Play Store policy violations that can get your app removed or suspended:**

1. **Keyword stuffing:** Don't list keywords or repeat them excessively
2. **Misleading claims:** Unsupported claims; ranking, pricing, and promotional claims are prohibited in the title, icon, and developer name even when a claim has evidence
3. **False functionality:** Screenshots or description showing features that don't exist
4. **Trademark violations:** Using another brand's name/logo without permission
5. **Inappropriate content for rating:** Mature content in an app rated Everyone
6. **Spam:** Low-quality or copycat apps with minimal functionality
7. **Deceptive behavior:** Fake reviews, incentivized reviews, manipulation of rankings

**References:**
- [Google Play metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en)

## Checklist before publishing

- [ ] Title: no more than 30 characters, clear name and purpose
- [ ] Short description: no more than 80 characters, clear value proposition
- [ ] Full description: up to 4,000 characters, relevant terms used naturally without a repetition quota
- [ ] Developer name: recognizable brand name
- [ ] Feature graphic: 1024x500, shows main benefit
- [ ] Screenshots: accurate, legible, and checked against current device specifications
- [ ] Content rating: completed honestly
- [ ] Category and up to five tags: accurately reflect the product
- [ ] Age rating: matches content
- [ ] Localization: translated if targeting non-English markets
- [ ] No policy violations: no keyword stuffing, false claims, or misleading screenshots

## Post-launch optimization

**Month 1:**
- Assess whether traffic supports a useful store listing experiment
- Monitor install conversion rate
- Read reviews for feature requests and complaints

**Month 2–3:**
- Update description based on most-searched keywords (from Search Terms report)
- Add user-requested features
- Respond to reviews (especially negative ones)

**Ongoing:**
- Update screenshots when major features change
- A/B test different elements every 3–6 months
- Localize to new markets as your app grows

## References

Official sources checked 2026-12-02 for this revision. Copy structures and design tips are recommendations, not fixed ranking rules. Recheck current Console requirements before submission.

- [Listing setup](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en)
- [Preview assets](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en)
- [Experiment setup and results](https://support.google.com/googleplay/android-developer/answer/12053285?hl=en)
- [Experiment best practices](https://google.play/business/store-listing-experiments/)
- [Metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en)
- [Category and tags](https://support.google.com/googleplay/android-developer/answer/9859673?hl=en)
- [Custom store listings](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en)
- [Discovery and ranking](https://support.google.com/googleplay/android-developer/answer/9958766?hl=en)
- [Search visibility](https://support.google.com/googleplay/android-developer/answer/9042516?hl=en)

**Last reviewed:** 2026-12-02
