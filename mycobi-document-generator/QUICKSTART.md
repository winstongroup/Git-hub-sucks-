# MYCOBI Document Generator - Quick Reference

## Installation
```bash
pip install -r requirements.txt
```

## Basic Usage

### Markdown to Word (Easiest! ⭐)
```python
from generators.markdown_converter import markdown_to_word

# Just write Markdown and convert!
markdown_to_word('my_file.md', 'Output_Name', 'executive')
```

### Quick Template Generation
```python
from templates.business_case import create_business_case

data = {'title': 'My Document', 'executive_summary': '...'}
create_business_case(data, 'output_filename', 'executive')
```

### Custom Document
```python
from generators.word_generator import WordGenerator

doc = WordGenerator(color_scheme='executive')
doc.add_title('My Title')
doc.add_heading('Section', level=1)
doc.add_paragraph('Content here')
doc.save('my_document')
```

## Color Schemes
- `executive` - Professional (Gold + Navy)
- `pitch` - Investors (Navy + Gold)
- `wellness` - Health-focused (Sage + Gold)
- `partnership` - Collaboration (Teal + Gold)

## Common Methods

### Text
```python
doc.add_title('Title', include_date=True)
doc.add_heading('Heading', level=1)  # level: 1, 2, or 3
doc.add_paragraph('Text', bold=False, italic=False)
```

### Lists
```python
doc.add_bullet_list(['Item 1', 'Item 2'])
```

### Tables
```python
data = [['Row1Col1', 'Row1Col2'], ['Row2Col1', 'Row2Col2']]
headers = ['Column 1', 'Column 2']
doc.add_table(data, headers=headers)
```

### Layout
```python
doc.add_section_divider()
doc.add_page_break()
doc.add_footer('Custom footer text')
```

## Brand Colors (RGB)
```python
from config.brand_colors import MYCOBIColors

MYCOBIColors.GOLD         # (212, 160, 23)
MYCOBIColors.NAVY_BLUE    # (30, 58, 138)
MYCOBIColors.TEAL         # (0, 163, 181)
MYCOBIColors.SAGE_GREEN   # (168, 181, 162)
MYCOBIColors.DARK_GRAY    # (51, 51, 51)
```

## File Locations
- **Output**: `output/` directory
- **Examples**: `examples/` directory
- **Logos**: `assets/logos/` directory

## Run Examples
```bash
cd examples
python markdown_to_word.py        # ⭐ Markdown converter
python generate_business_case.py
python custom_document.py
```

## Markdown Features Supported
✅ Headings (`# H1`, `## H2`, `### H3`)
✅ Paragraphs (regular text)
✅ Bullet lists (`-`, `*`, `+`)
✅ Numbered lists (`1.`, `2.`, `3.`)
✅ Tables (`| Column | Column |`)
✅ Horizontal rules (`---`, `***`, `___`)
✅ Basic bold/italic formatting
