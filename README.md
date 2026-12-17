# App Builder Skills

Battle-tested skills for indie app builders: from picking your niche to automated SEO pipelines. Built from real launches, not theory.

## What's Inside

### Mindset & Planning
- **app-building-mindset** – Core principles for building profitable indie apps
- **niche-selection** – Framework for finding and validating profitable niches
- **app-launch-playbook** – Complete checklist from idea to App Store submission
- **competitive-intelligence** – Find gaps in competitors' strategies and exploit them

### Content & Marketing
- **copywriting** – Frameworks for app descriptions, landing pages, and email outreach
- **news-topic-finder** – Discover trending topics worth writing about
- **automated-content-pipeline** – Monitor news and distribute social content automatically
- **appstore-header-loop** – Build a seamless looping App Store header and search-result video from your app's own assets

### SEO & Growth
- **app-marketing-website** – Build SEO-optimized marketing sites for your apps
- **backlink-outreach-pack** – Get high-quality backlinks through strategic partnerships
- **money-page-architect** – Craft landing pages that convert visitors into users
- **seo-council** – Multi-agent SEO review framework for better content
- **seo-technical** – Technical SEO checklist for better rankings
- **automated-seo-pipeline** – End-to-end SEO content creation and distribution
- **aso-seo-crossref** – Join App Store and Google keyword data for unified optimization
- **google-play-aso** – Google Play listing optimization: title, short and full description, feature graphic, store listing experiments
- **[google-play-listing-experiments](seo/google-play-listing-experiments/SKILL.md)** – Plan Google Play conversion tests, choose sensitivity, interpret results, and log decisions
- **[japan-app-store-insights](seo/japan-app-store-insights/SKILL.md)** – Research Japanese App Store terms, draft localized metadata and screenshots, and track evidence

## How to Use

Each skill is a standalone `.md` file you can use with Claude Code, Codex, or any agent that reads custom skills.

**Installation:**
1. Copy the folder of a skill you want to use
2. Place it in your agent's skills directory (e.g., `~/.claude/skills/`)
3. The agent will automatically discover and use it when relevant

**Direct use:**
Open the `SKILL.md` file and follow the step-by-step instructions. Most skills include:
- When to use it
- What you'll need (tools, accounts, data)
- Step-by-step procedure
- Templates and examples

### Try the keyword CSV checker offline

From the repository root, run with Python 3:

```sh
python3 seo/aso-seo-crossref/scripts/validate_keywords.py \
  seo/aso-seo-crossref/templates/input-keywords-template.csv --site myapp
```

It should print `OK: 2 keyword row(s) across 1 expected site(s).` No Astro
account, API key, or dependencies are needed for this check. To try your own
mapped export, pass its path and repeat `--site` for each exact `csv_site` in
your app configuration. The checker validates input structure, not keyword
metrics. The full [ASO × SEO workflow](seo/aso-seo-crossref/SKILL.md) is separate.

Found a confusing step or an input the checker gets wrong? See
[how to report it](CONTRIBUTING.md).

## Coming Soon

- **programmatic-seo-pages** – Generate SEO landing pages at scale
- **apple-search-ads-testing** – $100 keyword discovery before investing in SEO
- **weekly-rank-tracking** – Automated SEO rank monitoring and alerting
- **build-in-public-x** – Content strategy for sharing your journey on X

## License

MIT License - see [LICENSE](LICENSE) for details.

## About

These skills come from real indie app launches, not theory. They're designed to work with modern AI agents and can be adapted to your specific needs.

Built by indie app builders, for indie app builders.
