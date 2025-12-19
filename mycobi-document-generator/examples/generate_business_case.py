"""
Example: Generate MYCOBI Business Case Document
Demonstrates how to create a professional business case using the template
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from templates.business_case import create_business_case


def main():
    """Generate a sample MYCOBI business case document"""
    
    # Define business case data
    business_case_data = {
        'title': 'MYCOBI Accelerator Partnership Business Case',
        
        'executive_summary': (
            'MYCOBI is revolutionizing personalized wellness through AI-powered microbiome '
            'analysis and precision nutrition. With a $1.2M pre-seed round closed and strong '
            'traction in the wellness market, we are seeking accelerator partnerships to scale '
            'our operations, expand our customer base, and prepare for Series A fundraising. '
            'This partnership will provide strategic mentorship, network access, and resources '
            'to accelerate our path to market leadership.'
        ),
        
        'problem_statement': (
            'The global wellness industry lacks scientifically-backed, personalized solutions '
            'that address individual biological differences. Traditional nutrition approaches '
            'follow one-size-fits-all methodologies, resulting in suboptimal outcomes for consumers. '
            'Meanwhile, the gut microbiome—proven to affect everything from digestion to mental health—'
            'remains largely untapped in commercial wellness solutions. This represents a massive '
            'opportunity for innovation and market disruption.'
        ),
        
        'proposed_solution': (
            'MYCOBI combines cutting-edge microbiome sequencing with AI-driven insights to deliver '
            'personalized wellness recommendations. Our platform analyzes gut bacteria composition '
            'and provides actionable dietary, supplement, and lifestyle recommendations tailored to '
            'each individual. By partnering with leading accelerators, we will gain access to: '
            'mentorship from successful health-tech founders, introductions to strategic investors '
            'and partners, operational expertise to scale efficiently, and brand credibility to '
            'accelerate market penetration.'
        ),
        
        'market_opportunity': {
            'size': (
                'The global microbiome market is projected to reach $1.4 billion by 2028, growing '
                'at a CAGR of 22.3%. The broader personalized nutrition market is expected to exceed '
                '$16.6 billion by 2027. MYCOBI is positioned at the intersection of these high-growth '
                'markets, targeting health-conscious consumers willing to invest in science-backed '
                'wellness solutions.'
            ),
            'growth_rate': (
                'Our target market is expanding rapidly due to increasing consumer awareness of gut '
                'health, growing adoption of personalized medicine, rising prevalence of chronic diseases '
                'linked to poor nutrition, and mainstream acceptance of at-home health testing. We have '
                'already demonstrated product-market fit with strong early customer retention and NPS scores.'
            ),
            'target_segment': (
                'Primary: Health-conscious millennials and Gen Z consumers (ages 25-45) with disposable '
                'income and interest in preventive health. Secondary: Wellness professionals, nutritionists, '
                'and functional medicine practitioners seeking science-backed tools for clients. Tertiary: '
                'Corporate wellness programs looking to offer innovative employee health benefits.'
            )
        },
        
        'financial_projections': [
            {'Year': '2025', 'Revenue': '$500K', 'Customers': '1,200', 'Gross Margin': '68%'},
            {'Year': '2026', 'Revenue': '$2.5M', 'Customers': '6,000', 'Gross Margin': '72%'},
            {'Year': '2027', 'Revenue': '$8.5M', 'Customers': '20,000', 'Gross Margin': '75%'},
            {'Year': '2028', 'Revenue': '$22M', 'Customers': '50,000', 'Gross Margin': '78%'},
        ],
        
        'implementation_plan': [
            {
                'phase': 'Phase 1: Foundation',
                'timeline': 'Months 1-3',
                'description': (
                    'Complete accelerator onboarding, establish KPI tracking systems, and conduct '
                    'initial strategic planning sessions with mentors. Refine product positioning '
                    'and messaging based on accelerator feedback.'
                )
            },
            {
                'phase': 'Phase 2: Growth',
                'timeline': 'Months 4-6',
                'description': (
                    'Scale marketing efforts leveraging accelerator network, optimize customer '
                    'acquisition costs, and expand team with key hires. Begin conversations with '
                    'strategic partners and potential Series A investors.'
                )
            },
            {
                'phase': 'Phase 3: Scale',
                'timeline': 'Months 7-12',
                'description': (
                    'Launch new product features based on customer feedback, expand into adjacent '
                    'markets, and prepare comprehensive Series A materials. Achieve key milestones '
                    'that demonstrate scalability and market leadership.'
                )
            }
        ],
        
        'risk_analysis': [
            {
                'risk': 'Market Competition',
                'impact': 'Increased competition from established wellness brands or well-funded startups',
                'mitigation': (
                    'Strong IP protection, continuous innovation, and deep customer relationships. '
                    'First-mover advantage in personalized microbiome wellness space.'
                )
            },
            {
                'risk': 'Regulatory Changes',
                'impact': 'Potential new regulations affecting microbiome testing or health claims',
                'mitigation': (
                    'Proactive compliance monitoring, close relationships with regulatory experts, '
                    'and conservative approach to health claims. Build scientific advisory board.'
                )
            },
            {
                'risk': 'Customer Acquisition Cost',
                'impact': 'Rising CAC could impact unit economics and profitability timeline',
                'mitigation': (
                    'Diversified marketing channels, strong referral programs (35% of new customers), '
                    'and focus on organic growth through content marketing and partnerships.'
                )
            }
        ],
        
        'conclusion': (
            'MYCOBI represents a unique opportunity at the intersection of cutting-edge science, '
            'massive market demand, and proven early traction. An accelerator partnership will provide '
            'the strategic guidance, network access, and resources needed to transform our strong foundation '
            'into market-leading scale. With clear financial projections, a comprehensive growth strategy, '
            'and proactive risk management, we are positioned to deliver exceptional returns while '
            'revolutionizing how people approach personal wellness. We look forward to partnering with '
            'forward-thinking accelerators who share our vision of making personalized health accessible '
            'to everyone.'
        )
    }
    
    # Generate the document
    print("Generating MYCOBI business case document...")
    output_path = create_business_case(
        data=business_case_data,
        filename='MYCOBI_Accelerator_Business_Case',
        color_scheme='executive'
    )
    
    print(f"\n✅ Document generated successfully!")
    print(f"📄 Saved to: {output_path}")
    print(f"\n💡 Tip: You can customize the color scheme by changing the 'color_scheme' parameter")
    print(f"   Available schemes: 'executive', 'pitch', 'wellness', 'partnership'")


if __name__ == '__main__':
    main()
