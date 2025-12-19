# MYCOBI Document Generator

**Professional document generation toolkit with MYCOBI brand standards built-in.**

Generate beautiful, on-brand business documents in seconds—no design skills required. Perfect for accelerator applications, investor materials, partnership proposals, and more.

## 🎯 What Is This?

The MYCOBI Document Generator is a Python-based toolkit that automates the creation of professionally branded documents. It ensures every document follows MYCOBI's brand guidelines while saving hours of manual formatting work.

## ✨ Key Features

- **🎨 Brand Consistency**: All documents automatically follow MYCOBI color palette, typography, and styling
- **⚡ Fast Generation**: Create professional documents in seconds, not hours
- **📊 Multiple Formats**: Word documents, PowerPoint presentations, and PDFs (coming soon)
- **🎭 Template Library**: Pre-built templates for common business documents
- **🔧 Fully Customizable**: Low-level API for complete creative control
- **📈 Scalable**: As your team grows, everyone creates on-brand materials

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
cd mycobi-document-generator

# Install dependencies
pip install -r requirements.txt
```

### Generate Your First Document

**Method 1: From Markdown (Easiest!) 🎯**

```python
from generators.markdown_converter import markdown_to_word

# Write your content in Markdown, then convert
output_path = markdown_to_word(
    markdown_file='my_document.md',
    output_file='My_Document',
    color_scheme='executive'
)

print(f"Document saved to: {output_path}")
```

**Method 2: Using Templates**

```python
from templates.business_case import create_business_case

# Define your data
data = {
    'title': 'My Business Case',
    'executive_summary': 'Your summary here...',
    'problem_statement': 'The problem you're solving...',
    # ... more sections
}

# Generate the document
output_path = create_business_case(
    data=data,
    filename='My_Business_Case',
    color_scheme='executive'
)

print(f"Document saved to: {output_path}")
```

## 📚 Documentation

### Project Structure

```
mycobi-document-generator/
├── config/                    # Brand configuration
│   ├── brand_colors.py       # MYCOBI color palette
│   ├── typography.py         # Font and text styling
│   └── __init__.py           # Global settings
├── generators/               # Document generators
│   ├── base_generator.py    # Base class for all generators
│   ├── word_generator.py    # Word document generation
│   ├── markdown_converter.py # Markdown to Word converter ⭐
│   └── __init__.py
├── templates/                # Document templates
│   ├── business_case.py     # Business case template
│   └── __init__.py
├── exammarkdown_to_word.py  # Convert Markdown to Word ⭐
│   ├── sample_partnership.md # Sample Markdown file
│   ├── ples/                 # Usage examples
│   ├── generate_business_case.py
│   └── custom_document.py
├── assets/                   # Brand assets
│   ├── logos/               # MYCOBI logos
│   └── fonts/               # Custom fonts
├── output/                   # Generated documents
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

### Brand Colors

MYCOBI uses a carefully curated color palette:

```python
from config.brand_colors import MYCOBIColors

# Primary Colors
MYCOBIColors.GOLD         # #D4A017 - Primary brand color
MYCOBIColors.DARK_GRAY    # #333333 - Primary text
MYCOBIColors.NAVY_BLUE    # #1E3A8A - Trust, stability
MYCOBIColors.TEAL         # #00A3B5 - Innovation, growth
MYCOBIColors.SAGE_GREEN   # #A8B5A2 - Wellness, balance
```

### Color Schemes

Pre-configured color schemes for different document types:

- **`executive`**: Professional executive documents (Gold + Navy Blue)
- **`pitch`**: Investor pitch materials (Navy Blue + Gold)
- **`wellness`**: Wellness-focused documents (Sage Green + Gold)
- **`partnership`**: Partnership materials (Teal + Gold)

## 📖 Usage Examples

### Example 1: Markdown to Word (Recommended! ⭐)

The easiest way to create documents - just write Markdown!

```python
from generators.markdown_converter import markdown_to_word

# Convert any Markdown file to a MYCOBI Word document
markdown_to_word('my_proposal.md', 'Partnership_Proposal', 'partnership')
```

**Write your content in Markdown:**
```markdown
# My Partnership Proposal

## Executive Summary
We're excited to explore partnership opportunities...

## Key Benefits
- Benefit 1: Market access
- Benefit 2: Technology sharing
- Benefit 3: Revenue growth

## Financial Overview
| Year | Revenue | Growth |
|------|---------|--------|
| 2025 | $500K   | 100%   |
| 2026 | $2M     | 300%   |
```

**Run the converter:**
```bash
python examples/markdown_to_word.py
```

**Get a beautifully formatted MYCOBI document!** 🎉

### Example 2: Business Case (Template)

```python3
from templates.business_case import create_business_case

data = {
    'title': 'MYCOBI Accelerator Application',
    'executive_summary': 'MYCOBI is revolutionizing wellness...',
    'problem_statement': 'Current wellness solutions lack...',
    'proposed_solution': 'Our AI-powered platform...',
    'market_opportunity': {
        'size': 'The market is $1.4B by 2028...',
        'growth_rate': '22.3% CAGR...',
        'target_segment': 'Health-conscious millennials...'
    },
    'financial_projections': [
        {'Year': '2025', 'Revenue': '$500K', 'Customers': '1,200'},
        {'Year': '2026', 'Revenue': '$2.5M', 'Customers': '6,000'},
    ],
    'implementation_plan': [
        {
            'phase': 'Phase 1',
            'timeline': 'Q1 2025',
            'description': 'Launch and iterate...'
        }
    ],
    'risk_analysis': [
        {
            'risk': 'Market Competition',
            'impact': 'High',
            'mitigation': 'Strong IP and first-mover advantage'
        }
    ],
    'conclusion': 'MYCOBI represents a unique opportunity...'
}

create_busin4ss_case(data, 'Accelerator_Application', 'executive')
```

### Example 2: Custom Document (Low-Level API)

```python
from generators.word_generator import WordGenerator

# Create document with specific color scheme
doc = WordGenerator(color_scheme='partnership')

# Add content
doc.add_title('Partnership Proposal')
doc.add_heading('Overview', level=1)
doc.add_paragraph('We are excited to propose...')

# Add a bulleted list
benefits = [
    'Benefit 1: Access to technology',
    'Benefit 2: Co-branding opportunities',
    'Benefit 3: Revenue sharing'
]
doc.add_bullet_list(benefits)

# Add a table
data = [
    ['Plan', 'Price', 'Features'],
    ['Basic', '$99/mo', '100 tests/month'],
    ['Pro', '$299/mo', '500 tests/month']
]
doc.add_table(data[1:], headers=data[0])

# Add footer and save
doc.add_footer()
doc.save('Partnership_Proposal')
```

### Example 4: Run Pre-Built Examples

```bash
cd examples

# Convert Markdown to Word (recommended!)
python markdown_to_word.py

# Generate sample business case
python generate_business_case.py

# Generate custom partnership proposal
python custom_document.py
```

## 🎨 Customization

### Creating Custom Templates

```python
from generators.word_generator import WordGenerator

class MyCustomTemplate:
    def __init__(self, color_scheme='executive'):
        self.generator = WordGenerator(color_scheme)
    
    def generate(self, data):
        # Add your custom sections
        self.generator.add_title(data['title'])
        self.generator.add_heading('Section 1', level=1)
        # ... more content
        
        return self.generator
    
    def save(self, filename):
        return self.generator.save(filename)
```

### Modifying Brand Colors

Edit [config/brand_colors.py](config/brand_colors.py):

```python
class MYCOBIColors:
    # Add your custom colors
    CUSTOM_COLOR = RGBColor(100, 150, 200)
```

## 🛠️ Advanced Features

### Adding Metadata

```python
doc.add_metadata(
    title='My Document',
    subject='Business Proposal'
)
```

### Custom Styling

```python
# Bold and italic text
doc.add_paragraph('Important text', bold=True, italic=True)

# Custom tables with styling
doc.add_table(data, headers=headers, style='Medium Grid 1 Accent 1')

# Section dividers
doc.add_section_divider()

# Page breaks
doc.add_page_break()
```

### Date Formatting

```python
from datetime import datetime

# Format dates
date_str = doc.format_date(datetime.now(), format_type='medium')
# Output: "December 19, 2025"
```

## 📋 Requirements

- Python 3.8+
- python-docx >= 0.8.11
- python-pptx >= 0.6.21 (for PowerPoint, coming soon)
- reportlab >=omplete) ✅
- [x] Basic repository structure
- [x] Word document generator
- [x] Business case template
- [x] Brand color management
- [x] Typography system
- [x] Markdown to Word converter ⭐

### Phase 1 (Current) ✅
- [x] Basic repository structure
- [x] Word document generator
- [x] Business case template
- [x] Brand color management
- [x] Typography system

### Phase 2 (Next)
- [ ] PowerPoint generator
- [ ] Pitch deck template
- [ ] Partnership proposal template
- [ ] One-pager template

### Phase 3 (Future)
- [ ] PDF generation
- [ ] Email templates
- [ ] Executive summary template
- [ ] Financial report template

### Phase 4 (Vision)
- [ ] Web-based UI
- [ ] Real-time collaboration
- [ ] Template marketplace
- [ ] Integration with CRM/tools

## 💡 Use Cases

### Fundraising
- Investor pitch decks
- Business cases for accelerators
- Executive summaries
- Financial projections

### Partnership Development
- Partnership proposals
- Collaboration agreements
- Co-marketing materials

### Internal Operations
- Strategic planning documents
- Board meeting materials
- Quarterly business reviews

### Team Scaling
- Onboarding materials
- Standard operating procedures
- Training documents

## 🤝 Contributing

This is an internal MYCOBI tool. For questions or suggestions, contact the MYCOBI team.

## 📄 License

Proprietary - MYCOBI Internal Use Only

## 🎯 ROI & Benefits

### Time Savings
- **10+ hours per week** saved on document formatting
- **80% faster** document creation vs. manual methods
- **Instant** updates across all documents when brand changes

### Quality & Consistency
- **100% brand compliance** on every document
- **Professional appearance** without design skills
- **Consistent messaging** across all materials

### Scalability
- **Unlimited** team members can create documents
- **Zero onboarding** time for new team members
- **No bottlenecks** waiting for design resources

---

**Built with ❤️ by the MYCOBI Team**

*Transforming Lives Through Personalized Wellness*
