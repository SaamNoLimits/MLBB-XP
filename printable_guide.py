from fpdf import FPDF
import pandas as pd

# Create PDF
class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'MLBB Opponent Team Strategy Guide', 0, 1, 'C')
        self.set_font('Arial', '', 10)
        self.cell(0, 10, 'Generated on: 2025-09-08', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

def create_guide():
    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    
    # Title Page
    pdf.set_font('Arial', 'B', 24)
    pdf.cell(0, 40, 'MLBB Opponent Team', 0, 1, 'C')
    pdf.cell(0, 10, 'Comprehensive Strategy Guide', 0, 1, 'C')
    
    pdf.set_font('Arial', '', 12)
    pdf.ln(20)
    pdf.multi_cell(0, 8, 'This guide contains detailed analysis, counter strategies, and draft recommendations \
for the upcoming MLBB match. Use it to gain a competitive edge against the opponent team.', 0, 'C')
    
    # Table of Contents
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Table of Contents', 0, 1)
    pdf.ln(5)
    
    sections = [
        '1. Team Overview',
        '2. Hero Counter Guide',
        '3. Draft Strategy',
        '4. Game Plan by Phase',
        '5. Player Tendencies',
        '6. Recommended Compositions'
    ]
    
    for section in sections:
        pdf.set_font('Arial', '', 12)
        pdf.cell(0, 10, section, 0, 1)
    
    # Section 1: Team Overview
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, '1. Team Overview', 0, 1)
    pdf.ln(5)
    
    overview = {
        'Win Rate': '100% (4-0 in recent matches)',
        'Playstyle': 'Early game aggression with strong objective control',
        'Key Strengths': 'Teamfight execution, objective control, early game pressure',
        'Key Weaknesses': 'Struggles against split push, predictable draft patterns',
        'Average Game Time': '13:53'
    }
    
    pdf.set_font('Arial', '', 12)
    for k, v in overview.items():
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(40, 8, f'{k}:', 0, 0)
        pdf.set_font('Arial', '', 12)
        pdf.multi_cell(0, 8, v, 0, 1)
        pdf.ln(2)
    
    # Section 2: Hero Counter Guide
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, '2. Hero Counter Guide', 0, 1)
    pdf.ln(5)
    
    counters = {
        'Joy': 'Khufra (Best), Kaja, Akai, Franco',
        'Esmeralda': 'Thamuz, Uranus, Yu Zhong',
        'Kalea': 'Diggie, Kaja, Valir',
        'Zhuxin': 'Faramis, Lunox, Harley',
        'Claude': 'Chou, Saber, Eudora'
    }
    
    pdf.set_font('Arial', 'B', 12)
    for hero, counter in counters.items():
        pdf.cell(50, 8, f'{hero}:', 0, 0)
        pdf.set_font('Arial', '', 12)
        pdf.multi_cell(0, 8, counter, 0, 1)
        pdf.ln(2)
    
    # Section 3: Draft Strategy
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, '3. Draft Strategy', 0, 1)
    pdf.ln(5)
    
    draft = {
        'Ban Phase 1': 'Joy, Kalea, Esmeralda (Priority in this order)',
        'Priority Picks': 'Khufra, Lylia, Thamuz, Diggie',
        'Avoid Picking': 'Squishy backline without escape',
        'Ideal Composition': '1 Tank, 1 Fighter, 1 Mage, 1 MM, 1 Support'
    }
    
    for k, v in draft.items():
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(60, 8, f'{k}:', 0, 0)
        pdf.set_font('Arial', '', 12)
        pdf.multi_cell(0, 8, v, 0, 1)
        pdf.ln(2)
    
    # Save the PDF
    pdf.output('MLBB_Opponent_Guide.pdf', 'F')

if __name__ == '__main__':
    create_guide()
