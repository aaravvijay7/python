from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Personalized CUET 2025 Roadmap', ln=True, align='C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, ln=True, align='L')
        self.ln(2)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, body)
        self.ln()

pdf = PDF()
pdf.add_page()

pdf.chapter_title("🧠 Your Details")
pdf.chapter_body("""
- Study time: 3–4 hours/day
- Focus time: Flexible (no specific peak time)
- Weak subjects: Economics, English
- First CUET Paper: Likely English (8th May)
- Breaks included for a chill study flow
""")

pdf.chapter_title("📆 Daily Study Structure")
pdf.chapter_body("""
- Block 1: Subject 1 (1 hr 30 mins)
- Break: Chill/snack/walk (30 mins)
- Block 2: Subject 2 (1 hr 30 mins)
- Block 3 (optional): Light revision / English / IP (30–60 mins)
- Total time: Around 3.5–4 hrs/day
""")

pdf.chapter_title("📅 Apr 19–25: Foundation Week")
pdf.chapter_body("""
- Apr 19 (Fri): Economics – National Income + Money & Banking
- Apr 20 (Sat): BST – Planning + Organising + Marketing
- Apr 21 (Sun): Accountancy – NPO + Partnership
- Apr 22 (Mon): IP – Python basics + loops + input/output
- Apr 23 (Tue): English – Reading comp + grammar basics
- Apr 24 (Wed): Economics – Govt Budget + Forex
- Apr 25 (Thu): BST + Accountancy – Staffing + Company Accounts
""")

pdf.chapter_title("📅 Apr 26 – May 2: Practice & Polish Week")
pdf.chapter_body("""
- Apr 26 (Fri): Accountancy MCQs – Revise formats & formulas
- Apr 27 (Sat): BST + English MCQs – Case-based Qs focus
- Apr 28 (Sun): Economics MCQs – Graphs + theory
- Apr 29 (Mon): IP – Python programs + SQL Queries
- Apr 30 (Tue): Full English Mock – Reading + Grammar
- May 1 (Wed): Mixed Paper – BST + Eco (timed)
- May 2 (Thu): Accountancy + IP – Past papers
""")

pdf.chapter_title("📅 May 3–7: Final Push")
pdf.chapter_body("""
- May 3 (Fri): Full Mock – English + Accountancy + Eco
- May 4 (Sat): Revise English vocab + Python notes
- May 5 (Sun): Rapid revision – BST + Economics
- May 6 (Mon): Mock Paper – Business + IP
- May 7 (Tue): Light revision + rest + confidence boost
""")

pdf.chapter_title("✨ Bonus Tips")
pdf.chapter_body("""
- Use YouTube for weak areas (Economics, English)
- Make cheat sheets of formulas by May 1
- Take proper breaks to refresh your mind
- Sleep well before mock/test days
""")

pdf.output("Personalized_CUET_Roadmap.pdf")