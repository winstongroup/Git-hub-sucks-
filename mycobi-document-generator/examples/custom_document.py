"""
Example: Custom Word Document
Demonstrates low-level document creation with full control
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from generators.word_generator import WordGenerator


def main():
    """Create a custom Word document with MYCOBI branding"""
    
    # Initialize generator with partnership color scheme
    doc = WordGenerator(color_scheme='partnership')
    
    # Add title
    doc.add_title('Partnership Proposal', include_date=True)
    
    # Add executive summary
    doc.add_heading('Executive Summary', level=1)
    doc.add_paragraph(
        'MYCOBI is seeking strategic partnerships to accelerate our mission of making '
        'personalized wellness accessible to everyone. This proposal outlines the mutual '
        'benefits and collaboration opportunities available.'
    )
    
    # Add partnership benefits
    doc.add_heading('Partnership Benefits', level=1)
    
    doc.add_heading('For Partners', level=2)
    benefits = [
        'Access to cutting-edge microbiome technology',
        'Co-branding opportunities with innovative wellness brand',
        'Revenue sharing from referred customers',
        'Exclusive early access to new features and products'
    ]
    doc.add_bullet_list(benefits)
    
    doc.add_heading('For MYCOBI', level=2)
    mycobi_benefits = [
        'Expanded distribution channels',
        'Enhanced brand credibility through associations',
        'Increased customer acquisition',
        'Strategic guidance from industry experts'
    ]
    doc.add_bullet_list(mycobi_benefits)
    
    # Add partnership models
    doc.add_heading('Partnership Models', level=1)
    
    partnership_data = [
        ['Model', 'Description', 'Commitment'],
        ['Affiliate', 'Commission-based referrals', '3-month minimum'],
        ['Strategic', 'Deep integration and co-marketing', '12-month minimum'],
        ['Enterprise', 'White-label solutions', 'Custom terms']
    ]
    doc.add_table(partnership_data[1:], headers=partnership_data[0])
    
    # Add call to action
    doc.add_section_divider()
    doc.add_heading('Next Steps', level=1)
    doc.add_paragraph(
        'We would love to discuss how a partnership could benefit both organizations. '
        'Please contact us to schedule an initial consultation.',
        bold=True
    )
    
    # Add footer
    doc.add_footer()
    
    # Add metadata
    doc.add_metadata('MYCOBI Partnership Proposal', subject='Strategic Partnership Opportunity')
    
    # Save document
    output_path = doc.save('MYCOBI_Partnership_Proposal')
    
    print(f"✅ Custom document generated successfully!")
    print(f"📄 Saved to: {output_path}")


if __name__ == '__main__':
    main()
