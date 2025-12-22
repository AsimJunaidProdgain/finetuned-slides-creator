# PPT XML Schema Guide for Fine-Tuning

**Purpose:** This document defines the XML schema for converting markdown reports into structured PPT specifications.

**Pipeline:**
1. **Model 1 (This Schema):** Markdown Report → XML Slide Specification
2. **Model 2:** XML Slide Specification → HTML/PPT Render

---

## Table of Contents

1. [Output Format Overview](#1-output-format-overview)
2. [Slide Dimensions & Layout Grid (16:9)](#2-slide-dimensions--layout-grid-169)
   - [Typography System (Presentation-Wide Consistency)](#typography-system-presentation-wide-consistency)
3. [Core XML Structure](#3-core-xml-structure)
4. [Slide Types (12 Core Types)](#4-slide-types)
5. [Complete Tag Reference Library](#5-complete-tag-reference-library)
6. [Visualization & Chart Tags](#6-visualization--chart-tags)
7. [Template Variations (10 per type)](#7-template-variations)
8. [Content Extraction Rules](#8-content-extraction-rules)
9. [Complete Example Output](#9-complete-example-output)
10. [Slide Type Examples](#10-slide-type-examples)
11. [Implementation & Fine-Tuning Guidelines](#11-implementation--fine-tuning-guidelines)

---

## 1. Output Format Overview

### Why XML?
- ✅ Hierarchical structure matches slide/element nesting naturally
- ✅ Self-documenting with tags
- ✅ Easier for models to generate consistent structure
- ✅ Can embed design attributes directly in tags
- ✅ Can handle mixed content (text + formatting)

### Key Constraints
- **Slide Count:** 15-20 slides maximum
- **Template Variations:** 10 variations per slide type
-**Content Quantity:** Medium, should have important figures and also their details. Especially on pages with no graphs on charts, content should not be very empty.

VERY IMPORTANT: On slides with no charts or graph, have detailed points.
Example: Don't just add a point: "Projected to reach $5.81T by 2050 (IEA STEPS)"
But better if that's a point, keep it as a point and add some description below it for like a short explanation or detailing over the point.

---

## 2. Slide Dimensions & Layout Grid (16:9)

### Standard Slide Dimensions

All slides follow the **16:9 widescreen aspect ratio**, the modern standard for presentations.

| Property | Value | Notes |
|----------|-------|-------|
| **Aspect Ratio** | 16:9 | Widescreen standard |
| **Logical Width** | 1920 units | Reference for positioning |
| **Logical Height** | 1080 units | Reference for positioning |
| **Alternative px** | 1920 x 1080 px | Full HD equivalent |
| **PowerPoint inches** | 13.333" x 7.5" | Default PPT widescreen |

### Coordinate System

All position values in the XML use a **1920 x 1080 coordinate system**:
- **Origin (0, 0):** Top-left corner of slide
- **X-axis:** Left (0) to Right (1920)
- **Y-axis:** Top (0) to Bottom (1080)

```
┌────────────────────────────────────────────────────────────────┐
│ (0,0)                                               (1920,0)   │
│                                                                │
│                                                                │
│                       SLIDE AREA                               │
│                      1920 x 1080                               │
│                                                                │
│                                                                │
│ (0,1080)                                         (1920,1080)   │
└────────────────────────────────────────────────────────────────┘
```

### Safe Zones & Margins

Content should stay within safe zones to ensure visibility and professional appearance.

```
┌──────────────────────────────────────────────────────────────────────┐
│                           TOP MARGIN: 60                             │
│   ┌──────────────────────────────────────────────────────────────┐   │
│   │                                                              │   │
│ L │                                                              │ R │
│ E │                      CONTENT SAFE ZONE                       │ I │
│ F │                       1760 x 900                             │ G │
│ T │                                                              │ H │
│   │                    (80, 60) to (1840, 960)                   │ T │
│ 80│                                                              │ 80│
│   │                                                              │   │
│   └──────────────────────────────────────────────────────────────┘   │
│                          FOOTER ZONE: 120                            │
│                        (0, 960) to (1920, 1080)                      │
└──────────────────────────────────────────────────────────────────────┘
```

| Zone | Coordinates | Dimensions | Purpose |
|------|-------------|------------|---------|
| **Content Safe Zone** | (80, 60) to (1840, 960) | 1760 x 900 | Main content area |
| **Left Margin** | 0 to 80 | 80 units | Breathing room |
| **Right Margin** | 1840 to 1920 | 80 units | Breathing room |
| **Top Margin** | 0 to 60 | 60 units | Title clearance |
| **Footer Zone** | (0, 960) to (1920, 1080) | 1920 x 120 | Sources, page numbers |

### Position Attributes in XML

Elements can be positioned using absolute or relative positioning:

#### Absolute Positioning
```xml
<element x="80" y="60" width="1760" height="200">
  <!-- Content -->
</element>
```

#### Relative/Percentage Positioning (Recommended)
```xml
<element position="top_left" width="50%" height="auto" margin="80">
  <!-- Content -->
</element>
```

#### Position Presets

| Position Value | X | Y | Description |
|----------------|---|---|-------------|
| `top_left` | 80 | 60 | Top-left of safe zone |
| `top_center` | 960 | 60 | Top-center |
| `top_right` | 1840 | 60 | Top-right of safe zone |
| `center_left` | 80 | 480 | Middle-left |
| `center` | 960 | 480 | Dead center of slide |
| `center_right` | 1840 | 480 | Middle-right |
| `bottom_left` | 80 | 900 | Bottom-left of safe zone |
| `bottom_center` | 960 | 900 | Bottom-center |
| `bottom_right` | 1840 | 900 | Bottom-right of safe zone |
| `footer_left` | 80 | 1000 | Footer area left |
| `footer_right` | 1840 | 1000 | Footer area right |

### Typography Scale (16:9 Optimized)

Font sizes optimized for 16:9 slides at 1920x1080:

| Element Type | Size (units) | Equivalent pt | Max Characters/Line |
|--------------|--------------|---------------|---------------------|
| **Slide Title** | 44-56 | 44-56 pt | 40-50 chars |
| **Section Title** | 36-44 | 36-44 pt | 50-60 chars |
| **Subtitle** | 24-32 | 24-32 pt | 60-70 chars |
| **Body Large** | 20-24 | 20-24 pt | 70-80 chars |
| **Body Normal** | 16-20 | 16-20 pt | 80-90 chars |
| **Body Small** | 14-16 | 14-16 pt | 90-100 chars |
| **Caption/Footer** | 10-12 | 10-12 pt | 120+ chars |
| **Metric Value (Hero)** | 72-120 | 72-120 pt | 6-10 chars |
| **Metric Value (Medium)** | 48-64 | 48-64 pt | 8-12 chars |

### Typography System (MANDATORY - Presentation-Wide Binding)

**⚠️ CRITICAL:** Typography is defined ONCE in metadata and is BINDING for ALL slides. Individual slides CANNOT override font sizes. This ensures perfect uniformity.

#### How It Works

1. **Model analyzes** the full markdown report (content length, complexity, number of slides)
2. **Model decides** appropriate typography values based on content
3. **Model defines** the `<typography>` block in metadata with EXACT values
4. **ALL slides** reference these values via roles - NO explicit sizes allowed in content

#### Typography Block in Metadata (REQUIRED)

```xml
<presentation>
  <metadata>
    <title>Report Title</title>
    <!-- ... other metadata ... -->
    
    <!-- MANDATORY: Define typography ONCE, applies to ALL slides -->
    <typography>
      <font_family>Montserrat</font_family>
      
      <!-- EXACT sizes - model decides based on content analysis -->
      <!-- These values are BINDING across all slides -->
      <title_hero>48</title_hero>           <!-- Title slide main title -->
      <title_slide>32</title_slide>         <!-- All content slide titles -->
      <title_section>40</title_section>     <!-- Section divider titles -->
      <subtitle>18</subtitle>               <!-- All subtitles -->
      <body>14</body>                       <!-- All body text -->
      <body_large>16</body_large>           <!-- Emphasized body text -->
      <bullet_text>14</bullet_text>         <!-- Bullet point text -->
      <label>12</label>                     <!-- Labels, tags -->
      <caption>11</caption>                 <!-- Chart labels, annotations -->
      <footer>11</footer>                   <!-- Source text, page numbers - ALWAYS 11 -->
      <metric_hero>64</metric_hero>         <!-- Large hero numbers -->
      <metric_large>48</metric_large>       <!-- Secondary metrics -->
      <metric_medium>36</metric_medium>     <!-- Comparison metrics -->
      <metric_small>24</metric_small>       <!-- Small metrics, badges -->
      <callout_title>18</callout_title>     <!-- Callout box titles -->
      <callout_text>14</callout_text>       <!-- Callout box body -->
    </typography>
  </metadata>
</presentation>
```

#### Deciding Typography Values

When generating the XML, analyze the markdown and decide typography based on:

| Factor | Impact on Typography |
|--------|---------------------|
| **Content density** | Dense content → smaller body (14px), Light content → larger body (16px) |
| **Number of slides** | More slides → can use larger text, Fewer slides → may need smaller to fit |
| **Chart-heavy vs text-heavy** | Chart slides need smaller labels, Text slides need readable body |
| **Audience** | Executive → larger, cleaner. Technical → can be denser |

#### Typography Constraints

| Element | Minimum | Maximum | Notes |
|---------|---------|---------|-------|
| `title_hero` | 40 | 56 | Title slide only |
| `title_slide` | 28 | 36 | **SAME across ALL content slides** |
| `title_section` | 32 | 48 | Section dividers |
| `subtitle` | 14 | 20 | **SAME across ALL slides** |
| `body` | 12 | 16 | **SAME across ALL slides** |
| `footer` | 11 | 11 | **ALWAYS 11px - non-negotiable** |
| `metric_hero` | 48 | 72 | Hero numbers |
| All text | 11 | - | **Nothing below 11px** |

#### ENFORCEMENT RULES

**🚫 FORBIDDEN - Do NOT use explicit sizes in content:**
```xml
<!-- WRONG - explicit size creates inconsistency -->
<title size="32">Slide Title</title>
<title size="30">Another Title</title>  <!-- Different! Bad! -->
```

**✅ CORRECT - All content references typography roles:**
```xml
<!-- RIGHT - references metadata typography -->
<title>Slide Title</title>           <!-- Uses typography.title_slide -->
<title>Another Title</title>         <!-- Same size! Good! -->
<subtitle>Description</subtitle>     <!-- Uses typography.subtitle -->
<body>Content here</body>            <!-- Uses typography.body -->
<footer>Source: Data</footer>        <!-- Uses typography.footer = 11px always -->
```

#### Element-to-Typography Mapping

| XML Element | Typography Value Used |
|-------------|----------------------|
| `<title>` on title slide | `title_hero` |
| `<title>` on content slides | `title_slide` |
| `<title>` on section_divider | `title_section` |
| `<subtitle>` | `subtitle` |
| `<body>`, `<text>`, `<point>` | `body` or `bullet_text` |
| `<metric_highlight><value>` | `metric_hero` or `metric_large` |
| `<callout_box><title>` | `callout_title` |
| `<callout_box><text>` | `callout_text` |
| `<footer><source>` | `footer` (always 11px) |
| `<label>` | `label` |
| `<caption>` | `caption` |

#### Typography Uniformity Checklist

✅ **MUST DO:**
- Define `<typography>` block in metadata with ALL values
- Use SAME font family throughout
- Footer is ALWAYS 11px
- All titles on content slides use SAME size
- All body text uses SAME size
- All subtitles use SAME size

❌ **NEVER DO:**
- Add `size` attribute to content elements
- Use different title sizes on different slides
- Go below 11px for any text
- Mix font families
- Let individual slides override typography

---

### Layout Grid System

The slide is divided into a 12-column grid for flexible layouts:

```
┌──────────────────────────────────────────────────────────────────────┐
│  1  │  2  │  3  │  4  │  5  │  6  │  7  │  8  │  9  │ 10  │ 11  │ 12 │
│ 147 │ 147 │ 147 │ 147 │ 147 │ 147 │ 147 │ 147 │ 147 │ 147 │ 147 │ 147│
│     │     │     │     │     │     │     │     │     │     │     │    │
│     │     │     │     │     │     │     │     │     │     │     │    │
│     │     │     │     │     │     │     │     │     │     │     │    │
└──────────────────────────────────────────────────────────────────────┘
Column width: ~147 units (1760 / 12)
Gutter: 20 units between columns
```

#### Common Layout Patterns

| Layout | Column Spans | Use Case |
|--------|--------------|----------|
| **Full Width** | 1-12 (all) | Charts, tables, single focus |
| **Two Equal** | 1-6, 7-12 | Side-by-side comparison |
| **Content + Sidebar** | 1-8, 9-12 | Main content + callout |
| **Sidebar + Content** | 1-4, 5-12 | Visual left + text right |
| **Three Equal** | 1-4, 5-8, 9-12 | Three comparisons |
| **Four Equal** | 1-3, 4-6, 7-9, 10-12 | Four scenarios |

### Content Bounds by Slide Type

Recommended content dimensions for each slide type:

#### Title Slide
```xml
<slide type="title">
  <content_bounds>
    <title x="80" y="350" width="1760" height="150" align="center"/>
    <subtitle x="80" y="520" width="1760" height="80" align="center"/>
    <metadata_bar x="80" y="960" width="1760" height="60"/>
  </content_bounds>
</slide>
```

#### Executive Summary
```xml
<slide type="executive_summary">
  <content_bounds>
    <title x="80" y="60" width="1760" height="80"/>
    <left_section x="80" y="160" width="1000" height="720"/>
    <right_section x="1120" y="160" width="720" height="720"/>
    <footer x="80" y="960" width="1760" height="60"/>
  </content_bounds>
</slide>
```

#### Data Visualization
```xml
<slide type="data_visualization">
  <content_bounds>
    <title x="80" y="60" width="1760" height="60"/>
    <subtitle x="80" y="130" width="1760" height="40"/>
    <chart_area x="80" y="190" width="1760" height="680"/>
    <key_insight x="1400" y="800" width="400" height="80"/>
    <footer x="80" y="960" width="1760" height="60"/>
  </content_bounds>
</slide>
```

#### Comparison (4 columns)
```xml
<slide type="comparison">
  <content_bounds>
    <title x="80" y="60" width="1760" height="60"/>
    <subtitle x="80" y="130" width="1760" height="40"/>
    <column_1 x="80" y="190" width="400" height="700"/>
    <column_2 x="520" y="190" width="400" height="700"/>
    <column_3 x="960" y="190" width="400" height="700"/>
    <column_4 x="1400" y="190" width="400" height="700"/>
    <footer x="80" y="960" width="1760" height="60"/>
  </content_bounds>
</slide>
```

### Chart Sizing Guidelines

| Chart Type | Recommended Size | Min Width | Min Height |
|------------|------------------|-----------|------------|
| **Hero Chart** (full focus) | 1600 x 650 | 1400 | 500 |
| **Large Chart** | 1200 x 550 | 1000 | 450 |
| **Medium Chart** | 800 x 450 | 600 | 350 |
| **Small Chart** (dashboard) | 500 x 300 | 400 | 250 |
| **Thumbnail Chart** | 300 x 200 | 250 | 150 |

### Element Spacing Guidelines

| Spacing Type | Value (units) | Use Case |
|--------------|---------------|----------|
| **Section Gap** | 40-60 | Between major content blocks |
| **Element Gap** | 20-30 | Between related elements |
| **Text Line Height** | 1.4-1.6× | Line spacing multiplier |
| **Paragraph Gap** | 16-24 | Between paragraphs |
| **Bullet Indent** | 30-40 | Bullet point indentation |
| **Icon-Text Gap** | 12-16 | Space between icon and text |

### Updated Design Tag with Dimensions & Typography

The `<design>` tag should include dimension-aware attributes and can optionally override typography for special slides (like section dividers with inverted colors):

```xml
<design>
  <background_color>#FFFFFF</background_color>
  <accent_color>#0066CC</accent_color>
  <text_color>#000000</text_color>
  <text_secondary_color>#666666</text_secondary_color>
  <text_muted_color>#999999</text_muted_color>
  <layout>split_vertical</layout>
  
  <!-- 16:9 Dimension Specs -->
  <slide_dimensions>
    <width>1920</width>
    <height>1080</height>
    <aspect_ratio>16:9</aspect_ratio>
  </slide_dimensions>
  
  <margins>
    <left>80</left>
    <right>80</right>
    <top>60</top>
    <bottom>120</bottom>
  </margins>
  
  <grid_columns>12</grid_columns>
  <gutter>20</gutter>
  
  <!-- Optional: Slide-specific typography overrides -->
  <!-- Only use for special slides like dark-background section dividers -->
  <typography_override>
    <title_color>#FFFFFF</title_color>
    <subtitle_color>rgba(255,255,255,0.8)</subtitle_color>
  </typography_override>
</design>
```

#### Design + Typography Color Coordination

For different background colors, adjust text colors accordingly:

| Background | text_color | text_secondary | text_muted | accent_color |
|------------|------------|----------------|------------|--------------|
| `#FFFFFF` (White) | `#000000` | `#666666` | `#999999` | `#0066CC` |
| `#F8F9FA` (Light Gray) | `#1a1a2e` | `#4b5563` | `#9ca3af` | `#0066CC` |
| `#0066CC` (Accent/Dark) | `#FFFFFF` | `rgba(255,255,255,0.8)` | `rgba(255,255,255,0.6)` | `#FFFFFF` |
| `#1F2937` (Dark Theme) | `#F9FAFB` | `#D1D5DB` | `#9CA3AF` | `#60A5FA` |

### Updated Content Positioning Example

Here's a full example with 16:9 positioning:

```xml
<slide number="2" type="executive_summary" template="exec_summary_metric_hero_v1">
  <design>
    <background_color>#FFFFFF</background_color>
    <accent_color>#0066CC</accent_color>
    <layout>split_vertical</layout>
    <slide_dimensions>
      <width>1920</width>
      <height>1080</height>
    </slide_dimensions>
  </design>
  
  <content>
    <!-- Title: Full width at top -->
    <title 
      x="80" y="60" 
      width="1760" height="70"
      size="44" weight="bold" color="#000000">
      The Global Opportunity
    </title>
    
    <!-- Left section: 60% width -->
    <section 
      x="80" y="150" 
      width="1000" height="750"
      columns="1-7">
      
      <metric_highlight x="0" y="0" width="1000" height="250">
        <value size="96" weight="bold" color="#0066CC">$3.76T</value>
        <label size="20" color="#666666">Market Size in 2024</label>
        <context size="14" color="#999999">Growing from $1.29T in 2000</context>
      </metric_highlight>
      
      <bullet_points x="0" y="280" width="1000" height="400">
        <point icon="trend_up">Projected to reach $5.81T by 2050</point>
        <point icon="alert">Volume peak 2028-2030, then decline</point>
        <point icon="insight">Value growth driven by price post-2030</point>
      </bullet_points>
    </section>
    
    <!-- Right section: 40% width -->
    <section 
      x="1120" y="150" 
      width="720" height="750"
      columns="8-12">
      
      <callout_box 
        x="0" y="100" 
        width="720" height="300"
        style="warning" border_color="#FFC107">
        <icon>⚠️</icon>
        <title size="20" weight="bold">Peak in 2022</title>
        <text size="16">Market reached $4.65T during post-pandemic spike.</text>
      </callout_box>
    </section>
  </content>
  
  <!-- Footer: Bottom zone -->
  <footer x="80" y="980" width="1760" height="60">
    <source size="12" color="#999999" align="left">
      Source: OPEC ASB, IEA WEO, US EIA
    </source>
    <page_number size="12" color="#999999" align="right">
      2 / 10
    </page_number>
  </footer>
</slide>
```

---

## 3. Core XML Structure

### Root Structure

```xml
<presentation>
  <!-- Metadata (Presentation-Wide Settings) -->
  <metadata>
    <title>Report Title</title>
    <report_type>market_analysis</report_type>
    <total_slides>12</total_slides>
    <color_scheme>professional_blue</color_scheme>
    <audience>executive</audience>
    
    <!-- MANDATORY: Typography (BINDING for ALL slides - no overrides allowed) -->
    <typography>
      <font_family>Montserrat</font_family>
      <!-- Model decides these values based on content analysis -->
      <!-- Once set, ALL slides MUST use these exact values -->
      <title_hero>48</title_hero>
      <title_slide>32</title_slide>
      <title_section>40</title_section>
      <subtitle>18</subtitle>
      <body>14</body>
      <body_large>16</body_large>
      <bullet_text>14</bullet_text>
      <label>12</label>
      <caption>11</caption>
      <footer>11</footer>
      <metric_hero>64</metric_hero>
      <metric_large>48</metric_large>
      <metric_medium>36</metric_medium>
      <callout_title>18</callout_title>
      <callout_text>14</callout_text>
    </typography>
  </metadata>

  <!-- Individual Slides (NO size attributes - sizes come from typography) -->
  <slide number="1" type="title" template="corporate_title_v1">
    <design>
      <background_color>#FFFFFF</background_color>
      <accent_color>#0066CC</accent_color>
      <text_color>#000000</text_color>
      <layout>centered</layout>
    </design>
    
    <content>
      <!-- NO size attributes! Sizes inherited from typography -->
      <title>Report Title</title>           <!-- Uses typography.title_hero -->
      <subtitle>Subtitle here</subtitle>    <!-- Uses typography.subtitle -->
    </content>
    
    <footer>
      <source>Source citation</source>      <!-- Uses typography.footer (11px) -->
    </footer>
  </slide>

  <!-- More slides... -->
</presentation>
```

### Metadata Options

| Tag | Values | Description |
|-----|--------|-------------|
| `report_type` | `market_analysis`, `solution_guide`, `strategy_brief`, `comparison_report`, `forecast_report` | Type of source report |
| `color_scheme` | `professional_blue`, `corporate_grey`, `vibrant_multi`, `minimal_bw`, `dark_theme` | Overall color palette |
| `audience` | `executive`, `technical`, `general`, `board` | Target audience for content depth |

---

## 4. Slide Types

### 12 Core Slide Types

#### A. Opening Slides
| Type | Purpose | When to Use |
|------|---------|-------------|
| `title` | Cover slide with report title | Always first slide |
| `executive_summary` | Key findings, 1-2 big numbers, main insight | Always second slide |

#### B. Content Slides
| Type | Purpose | When to Use |
|------|---------|-------------|
| `section_divider` | Section breaks | Between major sections |
| `text_visual` | Text with supporting visual (50/50 split) | Explanatory content |
| `data_visualization` | Chart/graph as hero element | Data-driven insights |
| `comparison` | Side-by-side comparison (2-4 items) | Comparing options, scenarios |
| `table_data` | Structured data table | Detailed numeric data |
| `timeline` | Chronological events or phases | Historical progression, roadmaps |
| `process_flow` | Sequential steps or workflow | Implementation guides |

#### C. Insight Slides
| Type | Purpose | When to Use |
|------|---------|-------------|
| `key_insight` | Highlight box with critical finding | Important callouts |
| `takeaways` | Bulleted key points (3-5 items) | Summarizing sections |

#### D. Closing Slides
| Type | Purpose | When to Use |
|------|---------|-------------|
| `recommendations` | Action items with priority | Strategic guidance |
| `closing` | Thank you / Q&A | Always last slide |

---

## 5. Complete Tag Reference Library

### A. Presentation-Level Tags

```xml
<presentation>
  <metadata>
    <title>String</title>
    <report_type>market_analysis | solution_guide | strategy_brief | comparison_report | forecast_report</report_type>
    <total_slides>Integer</total_slides>
    <color_scheme>professional_blue | corporate_grey | vibrant_multi | minimal_bw | dark_theme</color_scheme>
    <audience>executive | technical | general | board</audience>
    
    <!-- Typography System (Required for uniform fonts) -->
    <typography>
      <font_family>Montserrat | Inter | Open Sans | Roboto | Source Sans Pro</font_family>
      <font_fallback>Arial, sans-serif</font_fallback>
      <min_font_size>11</min_font_size>
      <max_font_size>96</max_font_size>
      <scale>
        <title_hero size="48" weight="800" line_height="1.1"/>
        <title_slide size="32" weight="700" line_height="1.2"/>
        <title_section size="28" weight="700" line_height="1.2"/>
        <subtitle size="18" weight="400" line_height="1.4"/>
        <body_large size="16" weight="400" line_height="1.5"/>
        <body_normal size="14" weight="400" line_height="1.5"/>
        <body_small size="12" weight="400" line_height="1.5"/>
        <label size="11" weight="600" line_height="1.3"/>
        <caption size="11" weight="400" line_height="1.4"/>
        <footer size="11" weight="400" line_height="1.3"/>
        <metric_hero size="64" weight="800" line_height="1.0"/>
        <metric_large size="48" weight="700" line_height="1.0"/>
        <metric_medium size="36" weight="700" line_height="1.0"/>
        <metric_small size="24" weight="600" line_height="1.1"/>
      </scale>
    </typography>
  </metadata>
  <slide>...</slide>
</presentation>
```

#### Typography Tag Attributes

| Tag | Attribute | Values | Description |
|-----|-----------|--------|-------------|
| `font_family` | - | Font name string | Primary font for all text |
| `font_fallback` | - | CSS fallback stack | Fallback fonts if primary unavailable |
| `min_font_size` | - | Integer (≥11) | Minimum allowed font size |
| `max_font_size` | - | Integer (≤120) | Maximum allowed font size |
| `scale/*` | `size` | Integer | Font size in pixels |
| `scale/*` | `weight` | 100-900 | Font weight (400=regular, 700=bold) |
| `scale/*` | `line_height` | Decimal | Line height multiplier |

### B. Slide-Level Tags

```xml
<slide number="Integer" type="slide_type" template="template_id">
  <design>...</design>
  <content>...</content>
  <footer>...</footer>
  <notes>...</notes>
</slide>
```

**Slide Type Values:**
```
title | executive_summary | section_divider | text_visual | 
data_visualization | comparison | table_data | timeline | 
process_flow | key_insight | takeaways | recommendations | closing
```

### C. Design Tags

```xml
<design>
  <!-- Colors -->
  <background_color>HEX</background_color>
  <accent_color>HEX</accent_color>
  <text_color>HEX</text_color>
  <text_secondary_color>HEX</text_secondary_color>
  <text_muted_color>HEX</text_muted_color>
  
  <!-- Layout -->
  <layout>centered | split_vertical | split_horizontal | chart_dominant | multi_column | grid</layout>
  <columns>Integer (2-4)</columns>
  <emphasis>left | right | center | top | bottom</emphasis>
  
  <!-- Optional: Override presentation typography for this slide -->
  <typography_override>
    <title_color>HEX</title_color>
    <body_color>HEX</body_color>
  </typography_override>
</design>
```

**Color Properties:**
| Property | Purpose | Default (Light BG) | Default (Dark BG) |
|----------|---------|-------------------|-------------------|
| `text_color` | Primary text | `#000000` | `#FFFFFF` |
| `text_secondary_color` | Subtitles, descriptions | `#666666` | `rgba(255,255,255,0.8)` |
| `text_muted_color` | Captions, footnotes | `#999999` | `rgba(255,255,255,0.6)` |
| `accent_color` | Highlights, links, metrics | `#0066CC` | `#60A5FA` |

**Layout Options:**
| Layout | Description | Best For |
|--------|-------------|----------|
| `centered` | Content centered on slide | Title, closing, key insight |
| `split_vertical` | Left/right split | Text + visual |
| `split_horizontal` | Top/bottom split | Header + content |
| `chart_dominant` | Large chart with small text | Data visualization |
| `multi_column` | 2-4 equal columns | Comparisons |
| `grid` | 2x2 or 3x3 grid | Multiple items |

### D. Text Element Tags

**⚠️ IMPORTANT:** Text elements do NOT specify their own sizes. Sizes come from the `<typography>` block in metadata to ensure uniformity.

```xml
<!-- Text elements - sizes automatically inherited from metadata typography -->
<title>Slide Title Here</title>              <!-- Size from typography.title_slide -->
<subtitle>Description text</subtitle>         <!-- Size from typography.subtitle -->
<body>Body content here</body>               <!-- Size from typography.body -->
<main_text>Key insight text</main_text>      <!-- Size from typography.body_large -->
<label>Label text</label>                    <!-- Size from typography.label -->
<caption>Chart caption</caption>             <!-- Size from typography.caption -->

<!-- Only COLOR can be specified per-element (for dark/light backgrounds) -->
<title color="#FFFFFF">White title on dark bg</title>
<body color="#333333">Dark text on light bg</body>
```

**Element → Typography Mapping:**
| Element | Gets Size From | Typical Value |
|---------|----------------|---------------|
| `<title>` (title slide) | `typography.title_hero` | 48px |
| `<title>` (content slides) | `typography.title_slide` | 32px |
| `<title>` (section_divider) | `typography.title_section` | 40px |
| `<subtitle>` | `typography.subtitle` | 18px |
| `<body>` | `typography.body` | 14px |
| `<main_text>` | `typography.body_large` | 16px |
| `<label>` | `typography.label` | 12px |
| `<caption>` | `typography.caption` | 11px |
| `<point>` (bullets) | `typography.bullet_text` | 14px |
| `<source>` (footer) | `typography.footer` | 11px (always) |

**🚫 FORBIDDEN:**
```xml
<!-- NEVER do this - breaks uniformity -->
<title size="32">Title</title>
<title size="30">Another Title</title>
```

**✅ CORRECT:**
```xml
<!-- All titles get same size from typography.title_slide -->
<title>Title</title>
<title>Another Title</title>
```

### E. Structured Content Tags

#### Bullet Points
```xml
<bullet_points style="default|key_facts|numbered|icon_bullets">
  <point icon="icon_name">Text</point>
  <point>Text without icon</point>
</bullet_points>
```

**Available Icons:**
```
trend_up | trend_down | alert | insight | check | cross | 
star | target | clock | globe | chart | money | users | 
lightbulb | warning | info | success | error
```

#### Metric Highlight
```xml
<metric_highlight>
  <value size="Integer" weight="bold" color="HEX">$3.76T</value>
  <label size="Integer" color="HEX">Label text</label>
  <context size="Integer" color="HEX">Additional context</context>
</metric_highlight>
```

#### Callout Box
```xml
<callout_box style="info|warning|success|error" border_color="HEX">
  <icon>Emoji or icon name</icon>
  <title>Box Title</title>
  <text>Content text</text>
</callout_box>
```

#### Section (for layouts)
```xml
<section position="left|right|center|top|bottom" width="percentage">
  <!-- Content elements -->
</section>
```

#### Key Insight (inline)
```xml
<key_insight position="bottom_right|bottom_left|top_right" style="callout|badge">
  <text>Insight text</text>
</key_insight>
```

#### Icon Grid
```xml
<icon_grid columns="2|3|4">
  <item>
    <icon size="48">🚗</icon>
    <heading size="20" weight="bold">Heading</heading>
    <text>Description text</text>
  </item>
</icon_grid>
```

#### Supporting Metrics (for key insight slides)
```xml
<supporting_metrics>
  <metric>
    <label>Label</label>
    <value color="HEX">Value</value>
  </metric>
</supporting_metrics>
```

### F. Metadata Bar (for title slides)
```xml
<metadata_bar position="bottom|top">
  <item>Research Period: 2000-2050</item>
  <item>Report Date: December 18, 2025</item>
</metadata_bar>
```

### G. Footer Tags
```xml
<footer>
  <source size="10" color="#999999">Source: Citation text</source>
</footer>
```

---

## 6. Visualization & Chart Tags

### Main Visualization Container

```xml
<visualization type="chart_type" height="percentage" width="percentage" position="center|left|right">
  <chart_config>...</chart_config>
  <data_series>...</data_series>
  <annotations>...</annotations>
</visualization>
```

### Chart Configuration

```xml
<chart_config>
  <chart_type>line | bar | stacked_bar | area | pie | donut | scatter | combo</chart_type>
  
  <x_axis>
    <label>Axis Label</label>
    <type>time | category | numeric</type>
    <range>2000-2024</range>
    <format>YYYY | MMM YYYY</format>
  </x_axis>
  
  <y_axis>
    <label>Axis Label</label>
    <type>numeric | percentage | currency</type>
    <format>$0.00T | 0.0% | #,###</format>
    <min>Optional minimum</min>
    <max>Optional maximum</max>
  </y_axis>
  
  <y_axis_secondary>
    <!-- For dual-axis charts -->
  </y_axis_secondary>
  
  <colors>
    <primary>#0066CC</primary>
    <secondary>#FF6B35</secondary>
    <tertiary>#28A745</tertiary>
    <quaternary>#FFC107</quaternary>
  </colors>
  
  <legend position="top|bottom|left|right|none">true|false</legend>
  <grid_lines>true|false</grid_lines>
</chart_config>
```

### Data Series

```xml
<data_series>
  <series name="Series Name" color="HEX" type="line|bar|area">
    <point x="2000" y="1.29"/>
    <point x="2008" y="3.34" label="Optional Label"/>
    <point x="2024" y="3.76" highlight="true"/>
  </series>
  
  <!-- Multiple series for comparison -->
  <series name="Second Series" color="#FF6B35">
    <point x="2000" y="0.85"/>
    <!-- ... -->
  </series>
</data_series>
```

### Annotations

```xml
<annotations>
  <annotation x="2008" y="3.34" type="peak|drop|milestone|event">
    Annotation text
  </annotation>
  <annotation x="2020" type="vertical_line" color="#DC3545">
    Pandemic Start
  </annotation>
</annotations>
```

### Chart Type Guidelines

| Chart Type | Best For | Data Requirements |
|------------|----------|-------------------|
| `line` | Trends over time | Time series, continuous |
| `bar` | Category comparison | Discrete categories |
| `stacked_bar` | Part-to-whole over categories | Multiple series |
| `area` | Volume over time | Time series, cumulative |
| `pie` | Part-to-whole (single point) | 3-7 categories max |
| `donut` | Same as pie, modern look | 3-7 categories max |
| `scatter` | Correlation | Two numeric variables |
| `combo` | Dual metrics | Line + bar on dual axis |

---

## 7. Template Variations

### Naming Convention

```
{slide_type}_{style_description}_v{number}

Examples:
- title_corporate_centered_v1
- title_full_bleed_image_v2
- executive_summary_metric_hero_v1
- data_visualization_chart_dominant_v3
- comparison_side_by_side_v2
```

### Template Variations by Slide Type

#### `title` Templates (10 variations)
```
title_corporate_centered_v1    - Centered text, minimal, logo space
title_full_bleed_image_v2      - Background image with overlay
title_split_accent_v3          - Left accent bar, right-aligned text
title_gradient_background_v4   - Gradient background, white text
title_minimal_dark_v5          - Dark background, light text
title_boxed_v6                 - Text in bordered box
title_diagonal_split_v7        - Diagonal color split
title_photo_strip_v8           - Photo strip at bottom
title_geometric_v9             - Geometric accent shapes
title_subtitle_prominent_v10   - Large subtitle, smaller title
```

#### `executive_summary` Templates (10 variations)
```
exec_summary_metric_hero_v1       - Large metric left, bullets right
exec_summary_three_metrics_v2     - Three metrics in row
exec_summary_callout_dominant_v3  - Large callout box with bullets
exec_summary_split_visual_v4      - Text left, visual/icon right
exec_summary_dashboard_v5         - Multiple mini-metrics
exec_summary_single_focus_v6      - One huge metric, minimal text
exec_summary_cards_v7             - Card-based layout
exec_summary_timeline_v8          - Timeline with key metrics
exec_summary_quote_style_v9       - Key insight as quote
exec_summary_infographic_v10      - Infographic style
```

#### `data_visualization` Templates (10 variations)
```
data_viz_chart_hero_v1         - Full-width chart, title above
data_viz_chart_left_v2         - Chart left (60%), insights right
data_viz_chart_right_v3        - Insights left, chart right
data_viz_dual_chart_v4         - Two charts side by side
data_viz_chart_callout_v5      - Chart with callout annotation
data_viz_mini_multiples_v6     - Multiple small charts
data_viz_chart_table_v7        - Chart above, data table below
data_viz_annotated_v8          - Heavy annotations on chart
data_viz_progression_v9        - Before/after or timeline chart
data_viz_dashboard_v10         - Multiple KPI charts
```

#### `comparison` Templates (10 variations)
```
comparison_two_column_v1       - 2 equal columns
comparison_three_column_v2     - 3 equal columns
comparison_four_column_v3      - 4 equal columns
comparison_card_grid_v4        - Card-based comparison
comparison_versus_v5           - VS style (item vs item)
comparison_table_style_v6      - Table-like comparison
comparison_highlight_one_v7    - One option highlighted
comparison_pros_cons_v8        - Pros/cons layout
comparison_feature_matrix_v9   - Feature checklist matrix
comparison_visual_scale_v10    - Visual scale/spectrum
```

#### `takeaways` Templates (10 variations)
```
takeaways_numbered_list_v1     - Large numbers, text right
takeaways_icon_grid_v2         - Icons with descriptions
takeaways_cards_v3             - Card-based takeaways
takeaways_checkmarks_v4        - Checkmark bullets
takeaways_minimal_v5           - Clean, lots of whitespace
takeaways_highlight_box_v6     - Each takeaway in box
takeaways_two_column_v7        - Split into two columns
takeaways_arrow_flow_v8        - Arrows connecting points
takeaways_priority_v9          - Numbered by priority
takeaways_quote_style_v10      - Key points as quotes
```

#### `key_insight` Templates (10 variations)
```
key_insight_centered_v1        - Centered large text
key_insight_callout_box_v2     - Boxed insight
key_insight_icon_prominent_v3  - Large icon above text
key_insight_split_metrics_v4   - Insight with supporting metrics
key_insight_quote_v5           - Quote styling
key_insight_full_bleed_v6      - Full color background
key_insight_minimal_v7         - Ultra minimal
key_insight_stat_prominent_v8  - Stat as focus
key_insight_comparison_v9      - Before/after or vs insight
key_insight_annotated_v10      - With visual annotation
```

---

## 8. Content Extraction Rules

### What to Include in Slides

✅ **Always Include:**
- Key numbers and metrics (market size, growth rates, percentages)
- Main trends and findings
- Critical comparisons (scenarios, options, before/after)
- Strategic implications ("so what?")
- Visual data that tells a story (charts, graphs)
- Actionable recommendations

### What to Exclude

❌ **Never Include:**
- Detailed methodology descriptions
- Lengthy data source citations (summarize in footer)
- Detailed caveats and limitations (summarize or move to appendix)
- Historical background unless crucial to the story
- Repetitive information
- Technical details for executive audiences

### Section Handling Rules

#### Combination Rules
Combine sections when:
- Each section has <3 key points
- Topics are closely related
- Content would fit on one slide naturally

**Example:** "Volume Trends" + "Volume Drivers" → One "Volume Analysis" slide

#### Subdivision Rules
Split sections when:
- Section has 8+ key points
- Multiple distinct sub-topics
- Both chart AND detailed explanation needed

**Example:** "Forecast Scenarios" → "Base Case Forecast" slide + "Scenario Comparison" slide

### Content Transformation Example

**Original Report Section (verbose):**
```markdown
## 2. Historical Value Pool (2000-2024)

The global retail fuels value pool exhibited strong growth over the 
24-year historical period, punctuated by two major disruptions: the 
2008-2009 financial crisis and the 2020 COVID-19 pandemic.

**Table 1: Global Retail Fuels Value Pool by Year, 2000-2024 (Billion USD)**

| Year | Gasoline Value | Diesel Value | Total Value | YoY Growth |
|------|----------------|--------------|-------------|------------|
| 2000 | 632.4 | 659.4 | 1,291.7 | — |
| 2005 | 1,055.0 | 1,214.2 | 2,269.2 | +75.6% |
[... long table continues ...]

The value pool growth can be divided into four distinct phases:

Phase 1 (2000-2008): Rapid Expansion
- CAGR: 12.6%
- Drivers: Strong emerging market GDP growth...
[... 5 more paragraphs ...]
```

**Slide Output (concise):**
```xml
<slide number="4" type="data_visualization" template="data_viz_chart_hero_v1">
  <content>
    <title size="32" weight="bold">Historical Growth: $1.29T to $3.76T (2000-2024)</title>
    <subtitle size="16" color="#666666">4.55% CAGR with two major disruptions</subtitle>
    <visualization type="line_chart" height="70%" width="90%">
      <data_series>
        <series name="Value Pool">
          <point x="2000" y="1.29" label="Baseline"/>
          <point x="2008" y="3.34" label="Peak"/>
          <point x="2009" y="2.19" label="Crisis"/>
          <point x="2020" y="2.25" label="COVID"/>
          <point x="2022" y="4.65" label="Post-pandemic"/>
          <point x="2024" y="3.76" label="Current"/>
        </series>
      </data_series>
      <annotations>
        <annotation x="2008" type="peak">Financial Crisis</annotation>
        <annotation x="2020" type="drop">Pandemic</annotation>
      </annotations>
    </visualization>
  </content>
  <footer>
    <source>Source: OPEC ASB 2025, IEA</source>
  </footer>
</slide>
```

---

## 9. Complete Example Output

### Example: 10-Slide Executive Deck for Market Analysis Report

```xml
<presentation>
  <metadata>
    <title>Global Retail Fuels Value Pool (2000-2050)</title>
    <report_type>market_analysis</report_type>
    <total_slides>10</total_slides>
    <color_scheme>professional_blue</color_scheme>
    <audience>executive</audience>
    
    <!-- MANDATORY: Typography (BINDING for ALL slides) -->
    <!-- Model analyzed content and decided these values -->
    <!-- ALL slides MUST use these - NO individual size overrides -->
    <typography>
      <font_family>Montserrat</font_family>
      <title_hero>48</title_hero>
      <title_slide>32</title_slide>
      <title_section>40</title_section>
      <subtitle>18</subtitle>
      <body>14</body>
      <body_large>16</body_large>
      <bullet_text>14</bullet_text>
      <label>12</label>
      <caption>11</caption>
      <footer>11</footer>
      <metric_hero>64</metric_hero>
      <metric_large>48</metric_large>
      <metric_medium>36</metric_medium>
      <callout_title>18</callout_title>
      <callout_text>14</callout_text>
    </typography>
  </metadata>

  <!-- Slide 1: Title -->
  <!-- NO size attributes - uses typography.title_hero, typography.subtitle -->
  <slide number="1" type="title" template="title_corporate_centered_v1">
    <design>
      <background_color>#FFFFFF</background_color>
      <accent_color>#0066CC</accent_color>
      <layout>centered</layout>
    </design>
    <content>
      <title>Global Retail Fuels Value Pool</title>
      <subtitle>Motor Gasoline and Diesel (2000-2050)</subtitle>
      <metadata_bar position="bottom">
        <item>Research Period: 2000-2050</item>
        <item>Report Date: December 18, 2025</item>
      </metadata_bar>
    </content>
  </slide>

  <!-- Slide 2: Executive Summary -->
  <!-- NO size attributes - all text sizes from typography -->
  <slide number="2" type="executive_summary" template="exec_summary_metric_hero_v1">
    <design>
      <background_color>#FFFFFF</background_color>
      <accent_color>#0066CC</accent_color>
      <layout>split_vertical</layout>
    </design>
    <content>
      <section position="left" width="60%">
        <title>The Global Opportunity</title>
        <metric_highlight>
          <value color="#0066CC">$3.76T</value>
          <label>Market Size in 2024</label>
          <context>Growing from $1.29T in 2000 (CAGR 4.55%)</context>
        </metric_highlight>
        <bullet_points style="key_facts">
          <point icon="trend_up">Projected to reach $5.81T by 2050</point>
          <point icon="alert">Volume peak 2028-2030, then decline</point>
          <point icon="insight">Value growth driven by price post-2030</point>
        </bullet_points>
      </section>
      <section position="right" width="40%">
        <callout_box style="warning" border_color="#FFC107">
          <icon>⚠️</icon>
          <title>Peak in 2022</title>
          <text>Market reached $4.65T during post-pandemic spike. Current value represents normalization.</text>
        </callout_box>
      </section>
    </content>
    <footer>
      <source>Source: OPEC ASB, IEA WEO, US EIA</source>
    </footer>
  </slide>

  <!-- Slide 3: Historical Chart -->
  <!-- NO size attributes - uses typography.title_slide, typography.subtitle -->
  <slide number="3" type="data_visualization" template="data_viz_chart_hero_v1">
    <design>
      <background_color>#FFFFFF</background_color>
      <accent_color>#0066CC</accent_color>
      <layout>chart_dominant</layout>
    </design>
    <content>
      <title>Historical Growth (2000-2024)</title>
      <subtitle>$1.29T to $3.76T - CAGR 4.55%</subtitle>
      <visualization type="line_chart" height="70%" width="90%">
        <chart_config>
          <chart_type>line</chart_type>
          <x_axis>
            <label>Year</label>
            <type>time</type>
          </x_axis>
          <y_axis>
            <label>Value (Trillion USD)</label>
            <type>numeric</type>
            <format>$0.00T</format>
          </y_axis>
          <colors>
            <primary>#0066CC</primary>
          </colors>
          <legend position="none">false</legend>
        </chart_config>
        <data_series>
          <series name="Total Value" color="#0066CC">
            <point x="2000" y="1.29"/>
            <point x="2005" y="2.27"/>
            <point x="2008" y="3.34" label="Peak"/>
            <point x="2009" y="2.19" label="Crisis"/>
            <point x="2015" y="2.57"/>
            <point x="2020" y="2.25" label="COVID"/>
            <point x="2022" y="4.65" label="Record"/>
            <point x="2024" y="3.76"/>
          </series>
        </data_series>
        <annotations>
          <annotation x="2008" y="3.34" type="peak">Oil $147/bbl</annotation>
          <annotation x="2020" y="2.25" type="drop">Pandemic</annotation>
          <annotation x="2022" y="4.65" type="peak">Post-pandemic spike</annotation>
        </annotations>
      </visualization>
    </content>
    <footer>
      <source>Source: OPEC ASB 2025</source>
    </footer>
  </slide>

  <!-- Slide 4: Product Split -->
  <!-- NO size attributes -->
  <slide number="4" type="comparison" template="comparison_two_column_v1">
    <design>
      <background_color>#FFFFFF</background_color>
      <accent_color>#0066CC</accent_color>
      <layout>split_vertical</layout>
    </design>
    <content>
      <title>Gasoline vs Diesel (2024)</title>
      <comparison_grid columns="2">
        <item position="1">
          <header color="#0066CC">Gasoline</header>
          <metric>
            <value color="#0066CC">48.5%</value>
            <label>Volume Share</label>
          </metric>
          <details>
            <point>1,581 billion liters</point>
            <point>$1.76 trillion value</point>
            <point>$1.11/liter avg price</point>
          </details>
        </item>
        <item position="2">
          <header color="#FF6B35">Diesel</header>
          <metric>
            <value color="#FF6B35">51.5%</value>
            <label>Volume Share</label>
          </metric>
          <details>
            <point>1,675 billion liters</point>
            <point>$2.00 trillion value</point>
            <point>$1.19/liter avg price</point>
          </details>
        </item>
      </comparison_grid>
    </content>
  </slide>

  <!-- Slide 5: Volume Drivers -->
  <!-- NO size attributes -->
  <slide number="5" type="text_visual" template="takeaways_icon_grid_v2">
    <design>
      <background_color>#FFFFFF</background_color>
      <layout>grid</layout>
    </design>
    <content>
      <title>Key Volume Drivers (2000-2024)</title>
      <subtitle>22% cumulative volume growth despite efficiency gains</subtitle>
      <icon_grid columns="2">
        <item>
          <icon>🚗</icon>
          <heading>Fleet Expansion</heading>
          <text>Global vehicle fleet: 700M → 1.4B</text>
        </item>
        <item>
          <icon>📈</icon>
          <heading>Economic Growth</heading>
          <text>China & India drove incremental demand</text>
        </item>
        <item>
          <icon>⚡</icon>
          <heading>Efficiency Improvements</heading>
          <text>OECD vehicle efficiency +25%</text>
        </item>
        <item>
          <icon>🔋</icon>
          <heading>EV Adoption</heading>
          <text>30M EVs by 2024, displacing 1.3M bpd</text>
        </item>
      </icon_grid>
    </content>
  </slide>

  <!-- Slide 6: Forecast Chart -->
  <!-- NO size attributes -->
  <slide number="6" type="data_visualization" template="data_viz_chart_callout_v5">
    <design>
      <background_color>#FFFFFF</background_color>
      <layout>chart_dominant</layout>
    </design>
    <content>
      <title>Base Case Forecast: STEPS Scenario (2025-2050)</title>
      <subtitle>Value grows to $5.81T despite 18% volume decline</subtitle>
      <visualization type="line_chart" height="70%" width="90%">
        <chart_config>
          <chart_type>line</chart_type>
          <x_axis>
            <label>Year</label>
            <type>time</type>
          </x_axis>
          <y_axis>
            <label>Value (Trillion USD)</label>
            <format>$0.00T</format>
          </y_axis>
          <colors>
            <primary>#0066CC</primary>
          </colors>
        </chart_config>
        <data_series>
          <series name="Value Pool" color="#0066CC">
            <point x="2024" y="3.76" label="Current"/>
            <point x="2030" y="4.42"/>
            <point x="2040" y="4.89"/>
            <point x="2050" y="5.81" label="Forecast"/>
          </series>
        </data_series>
      </visualization>
      <key_insight position="bottom_right" style="callout">
        <text>+54% value growth despite -18% volume decline</text>
      </key_insight>
    </content>
    <footer>
      <source>Source: IEA WEO 2024 STEPS</source>
    </footer>
  </slide>

  <!-- Slide 7: Scenario Comparison -->
  <!-- NO size attributes -->
  <slide number="7" type="comparison" template="comparison_four_column_v3">
    <design>
      <background_color>#FFFFFF</background_color>
      <layout>multi_column</layout>
      <columns>4</columns>
    </design>
    <content>
      <title>2050 Scenarios: 21× Range</title>
      <subtitle>Profound uncertainty in EV adoption and policy</subtitle>
      <comparison_grid columns="4">
        <item position="1">
          <header color="#28A745">OPEC</header>
          <metric>
            <value>$7.96T</value>
          </metric>
          <details>
            <point>Slow EV adoption</point>
            <point>3.90T liters</point>
          </details>
        </item>
        <item position="2" highlight="true">
          <header color="#0066CC">STEPS</header>
          <metric>
            <value>$5.81T</value>
          </metric>
          <details>
            <point>Current policies</point>
            <point>2.65T liters</point>
          </details>
          <badge>BASE CASE</badge>
        </item>
        <item position="3">
          <header color="#FFC107">APS</header>
          <metric>
            <value>$2.80T</value>
          </metric>
          <details>
            <point>Climate pledges met</point>
            <point>1.49T liters</point>
          </details>
        </item>
        <item position="4">
          <header color="#DC3545">Net Zero</header>
          <metric>
            <value>$0.38T</value>
          </metric>
          <details>
            <point>1.5°C pathway</point>
            <point>0.20T liters</point>
          </details>
        </item>
      </comparison_grid>
    </content>
  </slide>

  <!-- Slide 8: Key Insight -->
  <!-- NO size attributes -->
  <slide number="8" type="key_insight" template="key_insight_split_metrics_v4">
    <design>
      <background_color>#F8F9FA</background_color>
      <accent_color>#0066CC</accent_color>
      <layout>centered</layout>
    </design>
    <content>
      <icon>📊</icon>
      <title color="#0066CC">Volume-Price Decoupling</title>
      <main_text>
        Post-2030, value pool growth will be driven primarily by price increases rather than volume growth—a fundamental shift from historical patterns.
      </main_text>
      <supporting_metrics>
        <metric>
          <label>Volume Change (2024-2050)</label>
          <value color="#DC3545">-18%</value>
        </metric>
        <metric>
          <label>Value Change (2024-2050)</label>
          <value color="#28A745">+54%</value>
        </metric>
      </supporting_metrics>
    </content>
  </slide>

  <!-- Slide 9: Strategic Implications -->
  <!-- NO size attributes -->
  <slide number="9" type="takeaways" template="takeaways_numbered_list_v1">
    <design>
      <background_color>#FFFFFF</background_color>
      <layout>centered_list</layout>
    </design>
    <content>
      <title>Strategic Implications</title>
      <takeaway_list style="numbered_highlights">
        <takeaway number="1" icon="📊">
          <heading color="#0066CC">Market Maturity</heading>
          <text>Entered mature phase in OECD. Future growth in emerging markets until ~2030.</text>
        </takeaway>
        <takeaway number="2" icon="📈">
          <heading color="#0066CC">Volume-Price Decoupling</heading>
          <text>Post-2030 value growth driven by prices, not volumes.</text>
        </takeaway>
        <takeaway number="3" icon="🔄">
          <heading color="#0066CC">Product Mix Shift</heading>
          <text>Gasoline share rises to 52% by 2050 as diesel faces commercial electrification.</text>
        </takeaway>
        <takeaway number="4" icon="🌍">
          <heading color="#0066CC">Geographic Shift</heading>
          <text>Emerging markets gain consumption share; developed markets retain price premium.</text>
        </takeaway>
      </takeaway_list>
    </content>
  </slide>

  <!-- Slide 10: Closing -->
  <!-- NO size attributes - uses typography.title_hero for title on closing slides -->
  <slide number="10" type="closing" template="closing_simple_v1">
    <design>
      <background_color>#0066CC</background_color>
      <layout>centered</layout>
    </design>
    <content>
      <title color="#FFFFFF">Questions?</title>
      <subtitle color="#FFFFFF">Thank you</subtitle>
    </content>
  </slide>

</presentation>
```

---

## 10. Slide Type Examples

**Note:** All examples below follow the typography binding rule - NO explicit size attributes. Sizes come from the `<typography>` block in metadata.

### 10.1 Section Divider

```xml
<!-- NO size attributes - sizes from typography -->
<slide number="3" type="section_divider" template="section_divider_accent_v1">
  <design>
    <background_color>#0066CC</background_color>
    <layout>centered</layout>
  </design>
  <content>
    <section_number color="#FFFFFF" opacity="0.3">01</section_number>
    <title color="#FFFFFF">Historical Analysis</title>
    <subtitle color="#FFFFFF" opacity="0.8">Market performance 2000-2024</subtitle>
  </content>
</slide>
```

### 10.2 Timeline

```xml
<!-- NO size attributes -->
<slide number="5" type="timeline" template="timeline_horizontal_v1">
  <design>
    <background_color>#FFFFFF</background_color>
    <layout>horizontal</layout>
  </design>
  <content>
    <title>Implementation Roadmap</title>
    <timeline_items direction="horizontal">
      <item position="1" status="complete">
        <date>Phase 1</date>
        <period>Months 1-3</period>
        <title>Foundation</title>
        <description>Platform setup, pilot launch</description>
      </item>
      <item position="2" status="in_progress">
        <date>Phase 2</date>
        <period>Months 4-6</period>
        <title>Expansion</title>
        <description>Behavioral targeting, A/B testing</description>
      </item>
      <item position="3" status="pending">
        <date>Phase 3</date>
        <period>Months 7-12</period>
        <title>Optimization</title>
        <description>AI/ML deployment, scale</description>
      </item>
    </timeline_items>
  </content>
</slide>
```

### 10.3 Table Data

```xml
<!-- NO size attributes -->
<slide number="6" type="table_data" template="table_clean_v1">
  <design>
    <background_color>#FFFFFF</background_color>
    <layout>centered</layout>
  </design>
  <content>
    <title>Vendor Comparison</title>
    <data_table style="striped">
      <columns>
        <column width="25%" align="left">Vendor</column>
        <column width="20%" align="center">AI/ML</column>
        <column width="20%" align="center">Integration</column>
        <column width="20%" align="center">Cost</column>
        <column width="15%" align="center">Fit</column>
      </columns>
      <rows>
        <row highlight="true">
          <cell>Sitecore</cell>
          <cell>⭐⭐⭐⭐</cell>
          <cell>⭐⭐⭐⭐⭐</cell>
          <cell>$100-350K</cell>
          <cell>✅ Best</cell>
        </row>
        <row>
          <cell>Adobe Target</cell>
          <cell>⭐⭐⭐⭐⭐</cell>
          <cell>⭐⭐⭐</cell>
          <cell>$100-500K</cell>
          <cell>⚠️ Good</cell>
        </row>
        <row>
          <cell>Optimizely</cell>
          <cell>⭐⭐⭐</cell>
          <cell>⭐⭐⭐⭐</cell>
          <cell>$50-300K</cell>
          <cell>✅ Good</cell>
        </row>
      </rows>
    </data_table>
  </content>
</slide>
```

### 10.4 Process Flow

```xml
<!-- NO size attributes -->
<slide number="7" type="process_flow" template="process_horizontal_v1">
  <design>
    <background_color>#FFFFFF</background_color>
    <layout>horizontal</layout>
  </design>
  <content>
    <title>Data Flow Architecture</title>
    <process_steps direction="horizontal" connector="arrow">
      <step number="1" color="#0066CC">
        <icon>🗃️</icon>
        <title>CDP</title>
        <description>Profile unification</description>
      </step>
      <step number="2" color="#28A745">
        <icon>🔄</icon>
        <title>Segmentation</title>
        <description>Real-time segments</description>
      </step>
      <step number="3" color="#FFC107">
        <icon>🎯</icon>
        <title>Decisioning</title>
        <description>AI/ML engine</description>
      </step>
      <step number="4" color="#DC3545">
        <icon>📱</icon>
        <title>Delivery</title>
        <description>Personalized content</description>
      </step>
    </process_steps>
  </content>
</slide>
```

### 10.5 Recommendations

```xml
<!-- NO size attributes -->
<slide number="11" type="recommendations" template="recommendations_priority_v1">
  <design>
    <background_color>#FFFFFF</background_color>
    <layout>centered_list</layout>
  </design>
  <content>
    <title>Recommendations</title>
    <recommendation_list>
      <recommendation priority="1" badge_color="#DC3545">
        <heading>Prioritize Sitecore or Optimizely</heading>
        <text>Best fit for composable architecture with Builder.io integration</text>
      </recommendation>
      <recommendation priority="2" badge_color="#FFC107">
        <heading>Implement Server-Side Decisioning</heading>
        <text>Avoid client-side flicker and performance issues</text>
      </recommendation>
      <recommendation priority="3" badge_color="#28A745">
        <heading>Start with Pilot (2-3 pages)</heading>
        <text>Validate approach before full-scale deployment</text>
      </recommendation>
    </recommendation_list>
  </content>
</slide>
```

---

## 11. Implementation & Fine-Tuning Guidelines

### Training Data Format

**Input:** Markdown report (full document)
**Output:** XML as specified in this schema

**Training Pairs Needed:** 100-500 examples across different report types

### Instruction Template for Fine-Tuning

```
Convert the following research report into a 10-15 slide executive presentation in XML format.

Follow these rules:
1. Extract only key insights, metrics, and strategic findings
2. Each slide should have ONE main message
3. Include design specifications (colors, layout, positions)
4. Include complete chart data with data points
5. Use appropriate slide types and templates from the schema
6. Combine related sections, split long sections
7. Maximum 15 slides, minimum 10 slides

TYPOGRAPHY RULES (CRITICAL):
1. Analyze the content and decide typography values ONCE
2. Define <typography> block in metadata with ALL font sizes
3. DO NOT use size attributes on any content elements
4. All slides MUST inherit sizes from the typography block
5. Footer is ALWAYS 11px, minimum font size is 11px

SCHEMA REFERENCE:
- Slide types: title, executive_summary, section_divider, text_visual, data_visualization, comparison, table_data, timeline, process_flow, key_insight, takeaways, recommendations, closing
- Always start with title slide, end with closing slide
- Executive summary should be slide 2

REPORT:
[markdown content]

OUTPUT:
<presentation>...</presentation>
```

### Quality Metrics for Validation

| Metric | Target | Validation Method |
|--------|--------|-------------------|
| Slide count | 10-15 | Automated count |
| Information density | 1 key message/slide | Human review |
| Chart data accuracy | 100% match to source | Automated comparison |
| Design consistency | Colors/fonts consistent | Schema validation |
| Completeness | All required tags present | XSD validation |
| Content relevance | Key insights extracted | Human review |

### Validation Steps

1. **Schema Validation:** Use XSD to validate XML structure
2. **Data Accuracy:** Compare chart data points to source document
3. **Slide Count:** Verify 10-15 slides
4. **Required Elements:** Check for title, exec summary, closing
5. **Design Consistency:** Verify color scheme matches throughout
6. **Typography Validation:** 
   - `<typography>` block exists in metadata
   - No `size` attributes on content elements
   - All values ≥ 11px

### Common Failure Modes to Avoid

1. **Too many slides (>15)** - Over-extraction of content
2. **Missing chart data** - Incomplete data_series elements
3. **Inconsistent design** - Different color schemes across slides
4. **Missing slide types** - Forgetting title or closing slides
5. **Verbose content** - Copying full paragraphs instead of key points
6. **Missing annotations** - Charts without key callouts
7. **Inconsistent typography** - Using `size` attributes on content elements instead of referencing typography block
8. **Missing typography block** - Forgetting to define `<typography>` in metadata
9. **Font size below minimum** - Using sizes smaller than 11px

---

## Appendix: Color Schemes

### Professional Blue (Default)
```
Primary: #0066CC
Secondary: #FF6B35
Accent: #28A745
Warning: #FFC107
Error: #DC3545
Background: #FFFFFF
Text Primary: #000000
Text Secondary: #666666
Text Muted: #999999
```

### Corporate Grey
```
Primary: #2C3E50
Secondary: #3498DB
Accent: #27AE60
Background: #ECF0F1
Text Primary: #2C3E50
Text Secondary: #7F8C8D
```

### Vibrant Multi
```
Primary: #6C5CE7
Secondary: #00CEC9
Tertiary: #FDCB6E
Accent: #E17055
Background: #FFFFFF
```

### Dark Theme
```
Primary: #60A5FA
Secondary: #34D399
Background: #1F2937
Surface: #374151
Text Primary: #F9FAFB
Text Secondary: #D1D5DB
```

---

*Document Version: 1.0*
*Created: December 2024*
*Purpose: Fine-tuning reference for MD → PPT XML conversion*

