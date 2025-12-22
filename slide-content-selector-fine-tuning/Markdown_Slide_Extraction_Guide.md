# Markdown Slide Extraction Guide

**Purpose:** This document defines the format for extracting slide content from markdown reports. The output uses XML as a wrapper with markdown content inside each slide.

**Pipeline:**
1. **Model 1 (This Guide):** Markdown Report → XML-wrapped Markdown Slides
2. **Model 2:** XML-wrapped Markdown → HTML Presentation

---

## Table of Contents

1. [Output Format Overview](#1-output-format-overview)
2. [Core Structure](#2-core-structure)
3. [Slide Types Reference](#3-slide-types-reference)
4. [Content Density Rules](#4-content-density-rules)
5. [Markdown Formatting for Slides](#5-markdown-formatting-for-slides)
6. [Content Extraction Rules](#6-content-extraction-rules)
7. [Complete Examples](#7-complete-examples)
8. [Quality Checklist](#8-quality-checklist)

---

## 1. Output Format Overview

### Format Summary

```xml
<presentation>
  <metadata>
    <title>Report Title</title>
    <total_slides>12</total_slides>
  </metadata>

  <slide number="1" type="title">
[Markdown content here]
  </slide>

  <slide number="2" type="executive_summary">
[Markdown content here]
  </slide>

  <!-- More slides... -->
</presentation>
```

### Key Principles

| Aspect | Rule |
|--------|------|
| **Wrapper** | XML with `<slide>` tags |
| **Content** | Pure markdown inside slides |
| **Slide Type** | Required attribute for HTML converter |
| **Design** | NOT included - handled by HTML model |
| **Slide Count** | 10-15 slides maximum |
| **Content Per Slide** | ONE key message, fits on single slide |

### Why This Format?

- ✅ **Simple:** Model extracts and condenses, doesn't design
- ✅ **Flexible:** Markdown handles all content types naturally
- ✅ **Clean separation:** Content model vs Design model
- ✅ **Type attribute:** Signals layout intent to HTML converter

---

## 2. Core Structure

### Root Structure

```xml
<presentation>
  <metadata>
    <title>Full Report Title</title>
    <total_slides>12</total_slides>
  </metadata>

  <slide number="1" type="title">
  ...
  </slide>

  <slide number="2" type="executive_summary">
  ...
  </slide>

  <!-- Slides 3-N -->

  <slide number="12" type="closing">
  ...
  </slide>
</presentation>
```

### Slide Tag Attributes

| Attribute | Required | Description |
|-----------|----------|-------------|
| `number` | Yes | Sequential slide number (1, 2, 3...) |
| `type` | Yes | Slide type from allowed list |

### Metadata Tags

| Tag | Required | Description |
|-----|----------|-------------|
| `<title>` | Yes | Full report/presentation title |
| `<total_slides>` | Yes | Total number of slides |

---

## 3. Slide Types Reference

The `type` attribute tells the HTML converter what layout/design to apply.

### Required Slide Types (Must Include)

| Type | Position | Purpose |
|------|----------|---------|
| `title` | Always Slide 1 | Cover slide with report title |
| `executive_summary` | Always Slide 2 | Key findings, main metrics |
| `closing` | Always Last | Thank you / Q&A |

### Content Slide Types (Use as Needed)

| Type | Purpose | When to Use |
|------|---------|-------------|
| `section_divider` | Section break | Between major sections |
| `key_metrics` | Highlight 2-4 important numbers | Key statistics to emphasize |
| `data_visualization` | Chart/graph focus | Data-driven insights, trends |
| `comparison` | Side-by-side comparison | Comparing options, scenarios, items |
| `table_data` | Structured data table | Detailed data in rows/columns |
| `timeline` | Chronological events | Historical progression, roadmaps |
| `process_flow` | Sequential steps | Implementation guides, workflows |
| `key_insight` | Single important finding | Critical callouts, "aha" moments |
| `takeaways` | Bulleted key points | Summarizing sections (3-5 items) |
| `recommendations` | Action items | Strategic guidance, next steps |

### Standard Slide Sequence (10-15 slides)

```
1. title
2. executive_summary
3. [content slides based on report - mix of types above]
4. ...
5. ...
...
N-1. takeaways OR recommendations
N. closing
```

---

## 4. Content Density Rules

### Golden Rule: ONE Message Per Slide

Each slide should convey a single key message that can be grasped in 3-5 seconds.

### Maximum Content Per Slide Type

| Slide Type | Max Content |
|------------|-------------|
| `title` | Title + subtitle + 2-3 metadata items |
| `executive_summary` | 1 hero metric + 3-5 bullet points + 1 callout |
| `key_metrics` | 2-4 metrics with labels |
| `data_visualization` | Title + 1 chart description/table + 1 insight |
| `comparison` | Title + 2-4 items compared (3-4 points each) |
| `table_data` | Title + table (max 5 columns, 6 rows) |
| `timeline` | Title + 3-5 timeline items |
| `process_flow` | Title + 3-5 steps |
| `key_insight` | 1 insight statement + 2-3 supporting points |
| `takeaways` | Title + 3-5 takeaway points |
| `recommendations` | Title + 3-4 recommendations |
| `section_divider` | Section title + optional subtitle |
| `closing` | Thank you message |

### Character Limits (Approximate)

| Element | Max Characters |
|---------|----------------|
| Slide title | 60 characters |
| Subtitle | 80 characters |
| Bullet point | 100 characters |
| Insight text | 150 characters |
| Table cell | 30 characters |

---

## 5. Markdown Formatting for Slides

### Text Hierarchy

```markdown
# Slide Title (H1) - Main title of slide

## Section Header (H2) - Within slide sections

**Bold text** - Emphasis, metrics, key terms

*Italic text* - Secondary emphasis, sources

`inline code` - Technical terms, specific values
```

### Bullet Points

```markdown
- Main point one
- Main point two
- Main point three

1. Numbered item one
2. Numbered item two
3. Numbered item three
```

### Metrics & Numbers

Use bold for key metrics:

```markdown
**$3.76T** - Market Size 2024

**+54%** growth projected by 2050

**18%** volume decline expected
```

### Tables

```markdown
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Data 1   | Data 2   | Data 3   |
| Data 4   | Data 5   | Data 6   |
```

### Callouts & Quotes

```markdown
> ⚠️ Important warning or callout text here

> 💡 Key insight or tip
```

### Data for Charts

For `data_visualization` slides, represent chart data as markdown tables:

```markdown
## Revenue Growth 2020-2024

| Year | Revenue ($B) |
|------|--------------|
| 2020 | 2.3 |
| 2021 | 2.8 |
| 2022 | 3.4 |
| 2023 | 3.9 |
| 2024 | 4.5 |

**Key Insight:** 96% growth over 4 years, CAGR 18.3%
```

### Icons/Emojis for Visual Cues

Use sparingly to add visual interest:

```markdown
- 📈 Growth trend
- ⚠️ Warning/risk
- ✅ Completed/positive
- 🎯 Target/goal
- 💡 Insight/idea
- 🔑 Key point
- 📊 Data point
- 🌍 Geographic
- ⏰ Time-related
```

### Source Citations

Always include sources at the bottom:

```markdown
*Source: Company Name, Report Year*
```

---

## 6. Content Extraction Rules

### What to Extract

✅ **Always Include:**
- Key numbers and metrics (market size, growth rates, percentages)
- Main trends and findings
- Critical comparisons
- Strategic implications ("so what?")
- Data for key charts
- Actionable recommendations

### What to Exclude

❌ **Never Include:**
- Detailed methodology
- Lengthy source citations (summarize)
- Detailed caveats
- Historical background unless crucial
- Repetitive information
- Technical jargon for executive audiences

### Section Handling

#### Combine Sections When:
- Each section has <3 key points
- Topics are closely related
- Content fits naturally on one slide

**Example:** "Volume Trends" + "Volume Drivers" → One slide

#### Split Sections When:
- Section has 8+ key points
- Multiple distinct sub-topics
- Both data AND explanation needed

**Example:** "Forecast" → "Base Case" slide + "Scenario Comparison" slide

### Transformation Example

**Original Report (verbose):**
```markdown
## Historical Value Pool (2000-2024)

The global retail fuels value pool exhibited strong growth over the 
24-year historical period, punctuated by two major disruptions: the 
2008-2009 financial crisis and the 2020 COVID-19 pandemic.

| Year | Gasoline Value | Diesel Value | Total Value | YoY Growth |
|------|----------------|--------------|-------------|------------|
| 2000 | 632.4 | 659.4 | 1,291.7 | — |
| 2001 | 598.2 | 612.8 | 1,211.0 | -6.2% |
| 2002 | 621.5 | 645.3 | 1,266.8 | +4.6% |
[... 20 more rows ...]

The value pool growth can be divided into four distinct phases:
Phase 1 (2000-2008): Rapid Expansion - CAGR: 12.6%
[... 5 paragraphs of detail ...]
```

**Extracted Slide (concise):**
```xml
<slide number="3" type="data_visualization">
## Historical Growth: $1.29T → $3.76T

**CAGR 4.55%** over 24 years with two major disruptions

| Year | Value ($T) | Event |
|------|------------|-------|
| 2000 | 1.29 | Baseline |
| 2008 | 3.34 | Pre-crisis peak |
| 2009 | 2.19 | Financial crisis |
| 2020 | 2.25 | COVID low |
| 2022 | 4.65 | Post-pandemic spike |
| 2024 | 3.76 | Current |

> 📈 Nearly 3× growth despite two major market disruptions

*Source: OPEC ASB 2025*
</slide>
```

---

## 7. Complete Examples

### Example 1: Market Analysis Report (10 slides)

```xml
<presentation>
  <metadata>
    <title>Global Retail Fuels Value Pool (2000-2050)</title>
    <total_slides>10</total_slides>
  </metadata>

  <slide number="1" type="title">
# Global Retail Fuels Value Pool

**Motor Gasoline and Diesel (2000-2050)**

- Research Period: 2000-2050
- Report Date: December 2025
- Scope: Global retail market
  </slide>

  <slide number="2" type="executive_summary">
## Executive Summary

**$3.76T** - Global Market Size (2024)

### Key Findings

- 📈 Projected to reach **$5.81T** by 2050
- ⚠️ Volume peak expected 2028-2030, then decline
- 💡 Post-2030 value growth driven by price, not volume
- 🌍 Emerging markets driving growth; OECD mature

> Peak reached **$4.65T** in 2022 during post-pandemic spike

*Source: OPEC ASB, IEA WEO, US EIA*
  </slide>

  <slide number="3" type="data_visualization">
## Historical Value Pool (2000-2024)

**$1.29T → $3.76T** | CAGR: 4.55%

| Year | Value ($T) | Event |
|------|------------|-------|
| 2000 | 1.29 | Baseline |
| 2008 | 3.34 | Pre-crisis peak |
| 2009 | 2.19 | Financial crisis -34% |
| 2020 | 2.25 | COVID impact |
| 2022 | 4.65 | Record high |
| 2024 | 3.76 | Normalized |

> Two major disruptions: 2008 financial crisis, 2020 pandemic

*Source: OPEC ASB 2025*
  </slide>

  <slide number="4" type="comparison">
## Gasoline vs Diesel (2024)

| Metric | Gasoline | Diesel |
|--------|----------|--------|
| **Volume Share** | 48.5% | 51.5% |
| **Value** | $1.76T | $2.00T |
| **Volume** | 1,581B liters | 1,675B liters |
| **Avg Price** | $1.11/liter | $1.19/liter |

> Diesel commands 8% price premium but faces faster electrification pressure
  </slide>

  <slide number="5" type="key_metrics">
## Key Volume Drivers

| Driver | Impact |
|--------|--------|
| 🚗 **Fleet Expansion** | 700M → 1.4B vehicles globally |
| 📈 **Economic Growth** | China & India drove incremental demand |
| ⚡ **Efficiency Gains** | OECD vehicle efficiency +25% |
| 🔋 **EV Adoption** | 30M EVs by 2024, displacing 1.3M bpd |

> Net result: +22% cumulative volume growth despite efficiency gains
  </slide>

  <slide number="6" type="data_visualization">
## Base Case Forecast: STEPS (2025-2050)

| Year | Volume (T liters) | Value ($T) |
|------|-------------------|------------|
| 2024 | 3.26 | 3.76 |
| 2030 | 3.40 | 4.42 |
| 2040 | 2.95 | 4.89 |
| 2050 | 2.65 | 5.81 |

**Key Insight:** Value grows **+54%** despite volume declining **-18%**

> Price increases offset volume decline post-2030

*Source: IEA WEO 2024 STEPS Scenario*
  </slide>

  <slide number="7" type="comparison">
## 2050 Scenarios: 21× Range

| Scenario | Value | Volume | Assumption |
|----------|-------|--------|------------|
| **OPEC** | $7.96T | 3.90T L | Slow EV adoption |
| **STEPS** | $5.81T | 2.65T L | Current policies |
| **APS** | $2.80T | 1.49T L | Climate pledges met |
| **Net Zero** | $0.38T | 0.20T L | 1.5°C pathway |

> ⚠️ Profound uncertainty: $0.38T to $7.96T possible outcomes
  </slide>

  <slide number="8" type="key_insight">
## Critical Insight: Volume-Price Decoupling

> Post-2030, value pool growth driven by **price increases** rather than volume—a fundamental shift from historical patterns.

| Metric | 2024-2050 Change |
|--------|------------------|
| Volume | **-18%** 📉 |
| Value | **+54%** 📈 |

This decoupling creates new strategic imperatives for market participants.
  </slide>

  <slide number="9" type="takeaways">
## Strategic Implications

1. 📊 **Market Maturity** - OECD markets mature; growth shifts to emerging markets until ~2030

2. 💰 **Value Over Volume** - Post-2030 value growth driven by prices, not volumes

3. ⛽ **Product Mix Shift** - Gasoline share rises to 52% by 2050 as diesel faces commercial electrification

4. 🌍 **Geographic Pivot** - Emerging markets gain consumption share; developed markets retain price premium
  </slide>

  <slide number="10" type="closing">
# Questions?

**Thank You**

Contact: research@company.com
  </slide>

</presentation>
```

### Example 2: Technology/Solution Report (12 slides)

```xml
<presentation>
  <metadata>
    <title>Website Hyperpersonalization: Enterprise Implementation Guide</title>
    <total_slides>12</total_slides>
  </metadata>

  <slide number="1" type="title">
# Website Hyperpersonalization

**Enterprise Solutions & Implementation Strategies**

- Focus: B2C Enterprise Implementation
- Stack: Composable Architecture + Builder.io
- Date: December 2025
  </slide>

  <slide number="2" type="executive_summary">
## Executive Summary

**$15.3B** - Global Personalization Software Market (2024)

### The Opportunity

- 📈 **89%** of marketers see positive ROI from personalization
- 💰 **20%** average revenue lift from hyperpersonalization
- ⚠️ Only **15%** of enterprises have mature personalization

> Companies with advanced personalization generate **40% more revenue** than average

*Source: McKinsey, Gartner 2024*
  </slide>

  <slide number="3" type="key_insight">
## The Personalization Maturity Gap

> **85% of enterprises** are stuck at basic segmentation while **leaders capture 40% more revenue** with AI-driven 1:1 personalization.

| Maturity Level | % of Companies | Revenue Impact |
|----------------|----------------|----------------|
| Basic (rules) | 55% | Baseline |
| Intermediate | 30% | +10-15% |
| Advanced (AI) | 15% | +30-40% |
  </slide>

  <slide number="4" type="comparison">
## Vendor Comparison

| Vendor | AI/ML | Integration | Cost/Year | Best For |
|--------|-------|-------------|-----------|----------|
| **Sitecore** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | $100-350K | Enterprise CMS |
| **Adobe Target** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | $100-500K | Adobe stack |
| **Optimizely** | ⭐⭐⭐ | ⭐⭐⭐⭐ | $50-300K | Experimentation |
| **Dynamic Yield** | ⭐⭐⭐⭐ | ⭐⭐⭐ | $75-400K | E-commerce |

> ✅ **Recommendation:** Sitecore or Optimizely for Builder.io composable stack
  </slide>

  <slide number="5" type="process_flow">
## Implementation Architecture

**Data Flow: 4-Stage Pipeline**

1. 🗃️ **CDP** → Unified customer profiles from all touchpoints

2. 🔄 **Segmentation** → Real-time behavioral segments

3. 🎯 **Decisioning** → AI/ML determines best content

4. 📱 **Delivery** → Personalized experience rendered

> Server-side decisioning recommended to avoid client-side flicker
  </slide>

  <slide number="6" type="timeline">
## Implementation Roadmap

| Phase | Timeline | Focus | Deliverables |
|-------|----------|-------|--------------|
| **Phase 1** | Months 1-3 | Foundation | CDP integration, 2-3 page pilot |
| **Phase 2** | Months 4-6 | Expansion | Behavioral targeting, A/B framework |
| **Phase 3** | Months 7-12 | Optimization | AI/ML models, full-site rollout |

> 🎯 Target: Measurable ROI by end of Phase 2
  </slide>

  <slide number="7" type="data_visualization">
## Expected ROI Timeline

| Month | Investment | Return | Cumulative ROI |
|-------|------------|--------|----------------|
| 3 | $150K | $50K | -67% |
| 6 | $250K | $200K | -20% |
| 9 | $300K | $450K | +50% |
| 12 | $350K | $800K | +129% |

**Breakeven: Month 7** | **12-Month ROI: 129%**

> Conservative estimate based on 15% conversion improvement
  </slide>

  <slide number="8" type="table_data">
## Key Success Metrics

| Metric | Baseline | Target | Measurement |
|--------|----------|--------|-------------|
| Conversion Rate | 2.5% | 3.5% | +40% |
| Bounce Rate | 45% | 35% | -22% |
| Avg Session Duration | 2:30 | 3:30 | +40% |
| Revenue/Visitor | $4.50 | $6.00 | +33% |
| Email CTR | 2.1% | 3.5% | +67% |

> Track weekly; expect improvements within 60 days of launch
  </slide>

  <slide number="9" type="takeaways">
## Key Success Factors

1. 🗃️ **Data Foundation First** - Clean, unified customer data is prerequisite

2. 🧪 **Start Small, Scale Fast** - Pilot on 2-3 high-traffic pages

3. 🤖 **Server-Side Decisioning** - Avoid client-side performance issues

4. 📊 **Measure Everything** - A/B test all personalization variants

5. 👥 **Cross-Functional Team** - Marketing + Engineering + Data Science
  </slide>

  <slide number="10" type="key_insight">
## Watch Out: Common Pitfalls

> ⚠️ **70% of personalization initiatives fail** due to these mistakes:

- ❌ Starting with technology, not strategy
- ❌ Poor data quality / siloed data
- ❌ Over-personalizing too fast (creepy factor)
- ❌ No control group for measurement
- ❌ Ignoring privacy / consent requirements
  </slide>

  <slide number="11" type="recommendations">
## Recommendations

### Immediate Actions (Next 30 Days)

1. **Audit current data** - Map customer data sources, identify gaps

2. **Select vendor** - Prioritize Sitecore or Optimizely for Builder.io stack

3. **Define pilot scope** - Choose 2-3 high-impact pages

### Success Criteria

- ✅ Pilot live within 90 days
- ✅ +20% conversion improvement on pilot pages
- ✅ Clear ROI case for Phase 2 expansion
  </slide>

  <slide number="12" type="closing">
# Questions?

**Thank You**

Next Step: Schedule vendor demos
  </slide>

</presentation>
```

---

## 8. Quality Checklist

### Before Submission

- [ ] **Slide count:** 10-15 slides total
- [ ] **Required slides present:** title (1), executive_summary (2), closing (last)
- [ ] **Each slide has `type` attribute:** From allowed list
- [ ] **One message per slide:** Can grasp in 3-5 seconds
- [ ] **Content fits slide:** Within density limits
- [ ] **Key metrics extracted:** Important numbers highlighted
- [ ] **Sources included:** Where applicable
- [ ] **Valid markdown:** Tables, bullets, formatting correct
- [ ] **No verbose content:** Condensed from source
- [ ] **Logical flow:** Slides tell coherent story

### Common Mistakes to Avoid

| Mistake | Fix |
|---------|-----|
| Too many slides (>15) | Combine related content |
| Too much text per slide | Extract only key points |
| Missing slide type | Add `type` attribute |
| Copying full paragraphs | Condense to bullets/metrics |
| No metrics highlighted | Bold key numbers |
| Tables too large | Max 5 cols × 6 rows |
| No sources | Add at slide bottom |
| Design instructions | Remove - HTML model handles |

---

## Appendix: Slide Type Quick Reference

```
REQUIRED:
  title              → First slide, report title
  executive_summary  → Second slide, key findings
  closing            → Last slide, thank you

CONTENT TYPES:
  section_divider    → Break between sections
  key_metrics        → 2-4 important numbers
  data_visualization → Chart/data focus
  comparison         → Side-by-side items
  table_data         → Data in rows/columns
  timeline           → Chronological events
  process_flow       → Sequential steps
  key_insight        → Critical finding
  takeaways          → Bullet summary
  recommendations    → Action items
```

---

*Document Version: 2.0*
*Created: December 2024*
*Purpose: Fine-tuning reference for MD → XML-wrapped Markdown Slides*

