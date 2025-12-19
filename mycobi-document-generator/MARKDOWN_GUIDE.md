# Markdown to Word - Usage Guide

## 🎯 The Easiest Way to Create MYCOBI Documents

Write in Markdown, get professionally formatted Word documents!

## Why Use Markdown?

- **Fast**: Write content without worrying about formatting
- **Portable**: Markdown works everywhere (GitHub, Notion, VS Code, etc.)
- **Version Control Friendly**: Track changes easily in Git
- **Focus on Content**: No distraction from formatting

## Quick Example

### Step 1: Write Markdown

Create `my_proposal.md`:

```markdown
# Partnership Proposal

## Overview
We're excited to partner with your organization...

## Benefits
- Market access
- Technology sharing
- Revenue growth

## Timeline
| Phase | Duration | Deliverable |
|-------|----------|-------------|
| 1     | 1 month  | Planning    |
| 2     | 3 months | Launch      |
```

### Step 2: Convert to Word

```python
from generators.markdown_converter import markdown_to_word

markdown_to_word('my_proposal.md', 'Partnership_Proposal', 'partnership')
```

### Step 3: Get Your Document!

Professional MYCOBI-branded Word document ready to send! 🎉

## Supported Markdown Features

### Headings
```markdown
# Heading 1
## Heading 2
### Heading 3
```

### Paragraphs
Just write normal text. Blank lines separate paragraphs.

### Lists

**Bullets:**
```markdown
- Item one
- Item two
- Item three
```

**Numbered:**
```markdown
1. First item
2. Second item
3. Third item
```

### Tables
```markdown
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Data A   | Data B   | Data C   |
| Data D   | Data E   | Data F   |
```

### Horizontal Rules
```markdown
---
```

### Formatting (Basic Support)
```markdown
**bold text**
*italic text*
```

## Usage Methods

### Method 1: Simple Function (Recommended)
```python
from generators.markdown_converter import markdown_to_word

# Convert with defaults
markdown_to_word('input.md')

# Customize output
markdown_to_word(
    markdown_file='input.md',
    output_file='Custom_Name',
    color_scheme='partnership',
    include_date=True
)
```

### Method 2: Converter Class (More Control)
```python
from generators.markdown_converter import MarkdownConverter

converter = MarkdownConverter(color_scheme='executive')
converter.convert_file('input.md', title='Custom Title')
output_path = converter.save('Output_Name')
```

### Method 3: From String
```python
from generators.markdown_converter import MarkdownConverter

markdown_text = """
# My Document
This is content generated from a string!
"""

converter = MarkdownConverter(color_scheme='pitch')
converter.convert_string(markdown_text)
converter.save('String_Document')
```

## Color Schemes

Choose the right scheme for your document:

- **`executive`** - Professional (Gold + Navy) - Default
- **`pitch`** - Investor materials (Navy + Gold)
- **`wellness`** - Health-focused (Sage + Gold)
- **`partnership`** - Collaboration (Teal + Gold)

```python
markdown_to_word('file.md', 'output', 'partnership')  # ← color scheme
```

## Command Line Usage

Run the example script:
```bash
cd examples
python markdown_to_word.py
```

## Tips & Best Practices

### 📝 Writing Tips
1. **Use descriptive headings** - They become styled section headers
2. **Keep tables simple** - Complex tables may not convert perfectly
3. **Use bullet points** - Great for highlighting key information
4. **Add horizontal rules** - Separate major sections visually

### 🎨 Formatting Tips
1. **First H1 becomes title** - Unless you specify a custom title
2. **H1, H2, H3 supported** - Deeper levels treated as H3
3. **Tables auto-styled** - Professional MYCOBI table formatting
4. **Lists auto-formatted** - Clean, consistent bullet styling

### 🚀 Workflow Tips
1. **Draft in Markdown** - Write fast, iterate quickly
2. **Convert when ready** - Generate Word doc for distribution
3. **Keep Markdown source** - Easy to update and regenerate
4. **Version control** - Track changes in Git

## Examples

### Business Proposal
```markdown
# Business Proposal
## Executive Summary
Our company seeks to partner...

## Financial Overview
| Metric | 2025 | 2026 |
|--------|------|------|
| Revenue| $1M  | $5M  |
```

### Meeting Notes
```markdown
# Team Meeting - December 19, 2025

## Attendees
- Sarah (CEO)
- Michael (CTO)
- Emily (Marketing)

## Key Decisions
1. Launch new feature in Q1
2. Hire 3 engineers
3. Attend 2 conferences
```

### Product Requirements
```markdown
# Feature Requirements

## Overview
We need to build...

## User Stories
- As a user, I want to...
- As an admin, I need to...

## Success Metrics
| KPI | Target |
|-----|--------|
| NPS | 60+    |
```

## Troubleshooting

**Q: My table isn't showing up correctly**
A: Ensure proper markdown table syntax with pipes (`|`) and a header separator row

**Q: Bold/italic formatting isn't working**
A: Currently basic support - formatting is preserved but may be simplified

**Q: Can I use images?**
A: Not yet - coming in future version

**Q: Can I customize fonts/colors?**
A: Yes! Edit `config/brand_colors.py` and `config/typography.py`

## Next Steps

1. Create a `.md` file with your content
2. Run `markdown_to_word('your_file.md', 'output_name')`
3. Find your document in `output/` directory
4. Send it with confidence! 🚀

---

**Pro Tip**: Keep a library of Markdown templates for different document types, then quickly generate new versions with updated content!
