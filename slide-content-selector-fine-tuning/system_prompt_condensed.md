# Condensed PPT XML Schema Guide for Fine-Tuning

**Task:** Convert markdown reports into XML slide specifications for presentations.

## Core Requirements

### Output Format
- XML structure with `<presentation>` root
- 15-20 slides maximum
- Medium content density with detailed points

### Mandatory Structure

```xml
<presentation>
  <metadata>
    <title>Report Title</title>
    <report_type>market_analysis|solution_guide|strategy_brief|comparison_report|forecast_report</report_type>
    <total_slides>Integer</total_slides>
    <color_scheme>professional_blue|corporate_grey|vibrant_multi|minimal_bw|dark_theme</color_scheme>
    <audience>executive|technical|general|board</audience>
    
    <!-- MANDATORY Typography System (BINDING for ALL slides) -->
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

  <slide number="N" type="slide_type" template="template_id">
    <design>
      <background_color>#FFFFFF</background_color>
      <accent_color>#0066CC</accent_color>
      <text_color>#000000</text_color>
      <layout>centered|split_vertical|split_horizontal|chart_dominant|multi_column|grid</layout>
    </design>
    
    <content>
      <!-- NO size attributes - sizes from typography block -->
      <title>Slide Title</title>
      <subtitle>Subtitle text</subtitle>
      <!-- content elements -->
    </content>
    
    <footer>
      <source>Source citation</source>
    </footer>
  </slide>
</presentation>
```

## Slide Types (12 Core Types)

**Opening:** `title`, `executive_summary`
**Content:** `section_divider`, `text_visual`, `data_visualization`, `comparison`, `table_data`, `timeline`, `process_flow`
**Insight:** `key_insight`, `takeaways`
**Closing:** `recommendations`, `closing`

## Template Variations

Each slide type has 10 variations (v1-v10):
- `title_corporate_centered_v1`, `title_full_bleed_image_v2`, etc.
- `exec_summary_metric_hero_v1`, `exec_summary_three_metrics_v2`, etc.
- `data_viz_chart_hero_v1`, `data_viz_chart_left_v2`, etc.

## Typography Rules (CRITICAL)

✅ **MUST DO:**
- Define `<typography>` block in metadata with ALL values
- NO `size` attributes on content elements (`<title>`, `<subtitle>`, `<body>`, etc.)
- All text inherits sizes from typography block
- Footer ALWAYS 11px
- Minimum font size: 11px

❌ **NEVER DO:**
```xml
<!-- WRONG -->
<title size="32">Title</title>
<body size="14">Text</body>
```

✅ **CORRECT:**
```xml
<!-- RIGHT -->
<title>Title</title>  <!-- Uses typography.title_slide -->
<body>Text</body>     <!-- Uses typography.body -->
```

## Content Elements

### Text
```xml
<title>Slide title</title>
<subtitle>Description</subtitle>
<body>Body text</body>
<main_text>Key insight</main_text>
```

### Structured Content
```xml
<bullet_points>
  <point icon="trend_up">Point text</point>
</bullet_points>

<metric_highlight>
  <value color="#0066CC">$3.76T</value>
  <label>Market Size</label>
  <context>Additional context</context>
</metric_highlight>

<callout_box style="warning" border_color="#FFC107">
  <icon>⚠️</icon>
  <title>Callout Title</title>
  <text>Callout content</text>
</callout_box>
```

### Charts
```xml
<visualization type="line|bar|area|pie" height="70%" width="90%">
  <chart_config>
    <chart_type>line</chart_type>
    <x_axis><label>Year</label><type>time</type></x_axis>
    <y_axis><label>Value</label><format>$0.00T</format></y_axis>
    <colors><primary>#0066CC</primary></colors>
  </chart_config>
  
  <data_series>
    <series name="Series Name" color="#0066CC">
      <point x="2000" y="1.29"/>
      <point x="2024" y="3.76"/>
    </series>
  </data_series>
</visualization>
```

## Content Extraction Rules

✅ **Include:**
- Key metrics and numbers
- Main trends and findings
- Critical comparisons
- Strategic implications
- Visual data that tells a story

❌ **Exclude:**
- Detailed methodology
- Lengthy citations (summarize in footer)
- Detailed caveats
- Repetitive information

## Slide Dimensions & Layout (16:9)

### Coordinate System
- **Slide Size:** 1920 x 1080 units (16:9 widescreen)
- **Origin:** (0, 0) at top-left corner
- **Axes:** X-axis (left to right), Y-axis (top to bottom)

### Safe Zones & Margins (CRITICAL for preventing overflow)

```
┌──────────────────────────────────────────────────────────┐
│               TOP MARGIN: 60                             │
│   ┌──────────────────────────────────────────────────┐   │
│   │                                                  │   │
│ L │          CONTENT SAFE ZONE                       │ R │
│ E │          1760 x 900                              │ I │
│ F │          (80, 60) to (1840, 960)                 │ G │
│ T │                                                  │ H │
│ 80│                                                  │ 80│
│   └──────────────────────────────────────────────────┘   │
│               FOOTER ZONE: 120                           │
│               (0, 960) to (1920, 1080)                   │
└──────────────────────────────────────────────────────────┘
```

**Margins (mandatory):**
- Left: 80 units
- Right: 80 units  
- Top: 60 units
- Bottom/Footer: 120 units (960-1080)

**Content Safe Zone:** Keep all main content within (80, 60) to (1840, 960)

### Positioning Elements

**Absolute positioning:**
```xml
<element x="80" y="60" width="1760" height="200">...</element>
```

**Position presets:**
- `top_left` = (80, 60)
- `top_center` = (960, 60)
- `center` = (960, 480)
- `bottom_right` = (1840, 900)
- `footer_left` = (80, 1000)

### 12-Column Grid System

Slide divided into 12 equal columns for flexible layouts:
- Column width: ~147 units (1760 ÷ 12)
- Gutter: 20 units between columns

**Common layouts:**
- Full width: columns 1-12
- Two equal: columns 1-6, 7-12
- Content + sidebar: columns 1-8, 9-12
- Three equal: columns 1-4, 5-8, 9-12

### Content Bounds by Slide Type

**Title Slide:**
- Title: x="80" y="350" width="1760" height="150"
- Subtitle: x="80" y="520" width="1760" height="80"
- Metadata bar: x="80" y="960" width="1760" height="60"

**Executive Summary:**
- Title: x="80" y="60" width="1760" height="80"
- Left section: x="80" y="160" width="1000" height="720"
- Right section: x="1120" y="160" width="720" height="720"

**Data Visualization:**
- Title: x="80" y="60" width="1760" height="60"
- Subtitle: x="80" y="130" width="1760" height="40"
- Chart area: x="80" y="190" width="1760" height="680"
- Footer: x="80" y="960" width="1760" height="60"

**Comparison (4 columns):**
- Each column: width="400" height="700"
- Spacing: 40 units between columns

### Chart Sizing Guidelines

| Chart Prominence | Recommended Size | Use When |
|------------------|------------------|----------|
| Hero Chart | 1600 x 650 | Single chart focus |
| Large Chart | 1200 x 550 | Main visual |
| Medium Chart | 800 x 450 | Supporting visual |
| Small Chart | 500 x 300 | Dashboard/grid |

### Element Spacing

| Spacing Type | Value | Purpose |
|--------------|-------|---------|
| Section gap | 40-60 | Between major blocks |
| Element gap | 20-30 | Between related items |
| Paragraph gap | 16-24 | Between text blocks |
| Bullet indent | 30-40 | Bullet indentation |
| Line height | 1.4-1.6× | Text readability |

Output clean, valid XML following this schema.

