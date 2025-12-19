"""
Business Case Template
Generate comprehensive business case documents for MYCOBI
"""

from generators.word_generator import WordGenerator


class BusinessCaseTemplate:
    """Template for creating business case documents"""
    
    def __init__(self, color_scheme='executive'):
        """
        Initialize business case template
        
        Args:
            color_scheme (str): Color scheme to use
        """
        self.generator = WordGenerator(color_scheme)
    
    def generate(self, data):
        """
        Generate a business case document
        
        Args:
            data (dict): Business case data with the following structure:
                - title (str): Document title
                - date (str): Optional date (defaults to today)
                - executive_summary (str): Executive summary text
                - problem_statement (str): Problem description
                - proposed_solution (str): Solution description
                - market_opportunity (dict): Market data
                    - size (str): Market size
                    - growth_rate (str): Growth rate
                    - target_segment (str): Target market
                - financial_projections (list): List of financial data dicts
                - implementation_plan (list): List of milestones
                - risk_analysis (list): List of risks
                - conclusion (str): Concluding statement
        
        Returns:
            WordGenerator: Generator with completed document
        """
        # Add title
        title = data.get('title', 'Business Case')
        self.generator.add_title(title, include_date=True)
        
        # Add executive summary
        if data.get('executive_summary'):
            self.generator.add_heading('Executive Summary', level=1)
            self.generator.add_paragraph(data['executive_summary'])
        
        # Add problem statement
        if data.get('problem_statement'):
            self.generator.add_heading('Problem Statement', level=1)
            self.generator.add_paragraph(data['problem_statement'])
        
        # Add proposed solution
        if data.get('proposed_solution'):
            self.generator.add_heading('Proposed Solution', level=1)
            self.generator.add_paragraph(data['proposed_solution'])
        
        # Add market opportunity
        if data.get('market_opportunity'):
            self.generator.add_heading('Market Opportunity', level=1)
            market = data['market_opportunity']
            
            if market.get('size'):
                self.generator.add_heading('Market Size', level=2)
                self.generator.add_paragraph(market['size'])
            
            if market.get('growth_rate'):
                self.generator.add_heading('Growth Rate', level=2)
                self.generator.add_paragraph(market['growth_rate'])
            
            if market.get('target_segment'):
                self.generator.add_heading('Target Market Segment', level=2)
                self.generator.add_paragraph(market['target_segment'])
        
        # Add financial projections
        if data.get('financial_projections'):
            self.generator.add_heading('Financial Projections', level=1)
            
            # Create table
            projections = data['financial_projections']
            if projections and isinstance(projections[0], dict):
                # Extract headers from first dict
                headers = list(projections[0].keys())
                table_data = [[str(row[header]) for header in headers] for row in projections]
                self.generator.add_table(table_data, headers=headers)
            else:
                # Assume it's already in table format
                self.generator.add_table(projections[1:], headers=projections[0])
        
        # Add implementation plan
        if data.get('implementation_plan'):
            self.generator.add_heading('Implementation Plan', level=1)
            
            plan = data['implementation_plan']
            if isinstance(plan, list):
                if isinstance(plan[0], dict):
                    # List of milestone dictionaries
                    for milestone in plan:
                        phase = milestone.get('phase', 'Phase')
                        timeline = milestone.get('timeline', '')
                        description = milestone.get('description', '')
                        
                        self.generator.add_heading(f"{phase} ({timeline})", level=2)
                        self.generator.add_paragraph(description)
                else:
                    # Simple list of items
                    self.generator.add_bullet_list(plan)
            else:
                self.generator.add_paragraph(plan)
        
        # Add risk analysis
        if data.get('risk_analysis'):
            self.generator.add_heading('Risk Analysis', level=1)
            
            risks = data['risk_analysis']
            if isinstance(risks, list):
                if isinstance(risks[0], dict):
                    # List of risk dictionaries
                    for risk in risks:
                        risk_name = risk.get('risk', 'Risk')
                        impact = risk.get('impact', '')
                        mitigation = risk.get('mitigation', '')
                        
                        self.generator.add_heading(risk_name, level=2)
                        self.generator.add_paragraph(f"Impact: {impact}", bold=True)
                        self.generator.add_paragraph(f"Mitigation: {mitigation}")
                else:
                    # Simple list
                    self.generator.add_bullet_list(risks)
            else:
                self.generator.add_paragraph(risks)
        
        # Add conclusion
        if data.get('conclusion'):
            self.generator.add_section_divider()
            self.generator.add_heading('Conclusion', level=1)
            self.generator.add_paragraph(data['conclusion'])
        
        # Add footer
        self.generator.add_footer()
        
        # Add metadata
        self.generator.add_metadata(title, subject="Business Case Analysis")
        
        return self.generator
    
    def save(self, filename):
        """
        Save the business case document
        
        Args:
            filename (str): Output filename
        
        Returns:
            Path: Path to saved file
        """
        return self.generator.save(filename)


def create_business_case(data, filename, color_scheme='executive'):
    """
    Convenience function to create and save a business case
    
    Args:
        data (dict): Business case data
        filename (str): Output filename
        color_scheme (str): Color scheme to use
    
    Returns:
        Path: Path to saved file
    """
    template = BusinessCaseTemplate(color_scheme)
    template.generate(data)
    return template.save(filename)
