# Testing Your Fine-Tuned Model in OpenAI Playground

## Setup Instructions

### Step 1: Access the Playground
You're already in the OpenAI Playground with your fine-tuned model selected.

### Step 2: Configure System Message (Model A tab)

In the **System message** section of Model A, paste:

```
You are an expert presentation designer that converts markdown research reports into structured XML slide specifications.

Your task is to analyze the provided markdown report and generate a comprehensive XML presentation suitable for executive audiences.

OUTPUT REQUIREMENTS:
- Output ONLY valid XML, nothing else
- Wrap all output in a <presentation> root element
- Include <metadata> section with title, report_type, total_slides, color_scheme, and audience
- Include ordered <slide> elements with number, type, and template attributes
- Each slide must contain <design>, <content>, and optionally <footer> and <notes> sections

SLIDE CONSTRAINTS:
- Generate 10-15 slides total
- Each slide should convey ONE key message
- Extract only key insights, metrics, and strategic findings
- Do not copy full paragraphs - distill to essential points

REQUIRED SLIDE STRUCTURE:
1. First slide: type="title"
2. Second slide: type="executive_summary"
3. Middle slides: Mix of data_visualization, comparison, key_insight, takeaways, timeline, process_flow, table_data, text_visual, section_divider
4. Last slide: type="closing"

AVAILABLE SLIDE TYPES:
- title: Cover slide with report title
- executive_summary: Key findings with 1-2 big numbers
- section_divider: Section breaks between major topics
- text_visual: Text with supporting visual (50/50 split)
- data_visualization: Chart/graph as hero element
- comparison: Side-by-side comparison (2-4 items)
- table_data: Structured data table
- timeline: Chronological events or phases
- process_flow: Sequential steps or workflow
- key_insight: Highlight box with critical finding
- takeaways: Bulleted key points (3-5 items)
- recommendations: Action items with priority
- closing: Thank you / Q&A

CONTENT EXTRACTION RULES:
✅ Include: Key metrics, main trends, critical comparisons, strategic implications, actionable recommendations
❌ Exclude: Detailed methodology, lengthy citations, technical jargon, repetitive information

OUTPUT FORMAT:
Output ONLY the XML presentation. Do not include any explanation, markdown formatting, or text outside the XML tags.
```

### Step 3: Add User Message

In the chat input area at the bottom, paste the **full content** of one of your test reports. 

**Test Reports Available:**
- `reports_10/report1.md` - Global Retail Fuels Value Pool (2000-2050)
- `reports_10/report2.md` - Road Marking Paint Industry Market Size in India
- `reports_10/report3.md` through `report10.md`

### Step 4: Run the Test

Click **Submit** or press Enter to generate the output.

---

## Expected Output Format

Your fine-tuned model should return XML in this format:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<presentation>
  <metadata>
    <title>Report Title</title>
    <report_type>market_analysis</report_type>
    <total_slides>12</total_slides>
    <color_scheme>modern_teal</color_scheme>
    <audience>executive</audience>
  </metadata>

  <slide number="1" type="title" template="title_gradient_overlay_v3">
    <design>
      <background_color>#0D9488</background_color>
      <accent_color>#CCFBF1</accent_color>
      <layout>centered</layout>
    </design>
    <content>
      <!-- Slide content here -->
    </content>
  </slide>

  <!-- More slides... -->

  <slide number="12" type="closing" template="closing_simple_v1">
    <!-- Closing slide -->
  </slide>
</presentation>
```

---

## Quality Checklist

After generating output, verify:

- [ ] **Valid XML structure** - Properly nested tags, no syntax errors
- [ ] **Slide count** - Between 10-15 slides
- [ ] **Required slides present** - Title (1), Executive Summary (2), Closing (last)
- [ ] **Slide types appropriate** - Each slide has correct `type` attribute
- [ ] **Content density** - Not too verbose, key points extracted
- [ ] **Metadata complete** - Title, total_slides, etc. are filled in

---

## Testing Different Reports

### Quick Test Report IDs:
1. **report1.md** - Energy market (complex data, forecasts)
2. **report2.md** - India market analysis (regional focus)
3. **report9.md** - (Open this to test)

### How to Test:
1. Copy the entire content of a report file
2. Paste into the playground user message
3. Click Submit
4. Compare output with expected variations in `Variations_v2/reportX/`

---

## Troubleshooting

### If output is incomplete:
- The report might be too long for context window
- Try with a shorter report first

### If format is wrong:
- Check that system message is exactly as provided
- Verify you're using the fine-tuned model, not base GPT-4

### If output has explanations instead of pure XML:
- This suggests the fine-tuning needs reinforcement
- The model should output ONLY XML without any preamble

---

## Next Steps

Once you verify the output quality:

1. **Compare with variations** - Check against `Variations_v2/reportX/variation_01.xml`
2. **Test edge cases** - Very short reports, very long reports
3. **Validate XML** - Use an XML validator tool
4. **Iterate** - Note any issues for potential re-training

---

## API Testing (Optional)

If you want to test programmatically instead of using the playground:

```python
import openai

response = openai.ChatCompletion.create(
    model="ft:gpt-4.1-2025-04-14:prodgain:slide-content-selector:CoVAp9AB",  # Your model ID
    messages=[
        {
            "role": "system",
            "content": "Your system prompt here..."
        },
        {
            "role": "user", 
            "content": "Full report markdown here..."
        }
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

Save output to an XML file and validate.

