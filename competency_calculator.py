# competency_calculator.py
# Smart Competency Diagnostic & Candidate Profile Score Calculator
# Supports Multiple Candidates + PDF Report Generation

import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

def calculate_profile_score(scores, weights):
    """Calculate weighted profile score."""
    total_weighted_score = 0
    total_weight = sum(weights.values())
    for competency in scores:
        total_weighted_score += scores[competency] * weights[competency]
    return total_weighted_score / total_weight

def get_feedback(score):
    """Return recommendation based on profile score."""
    if score >= 4:
        return "✅ Strong candidate — Highly Recommended"
    elif score >= 3:
        return "⚠️ Moderate candidate — Some upskilling needed"
    else:
        return "❌ Not suitable — Major skill gap"

def create_chart(scores, filename="chart.png"):
    """Generate bar chart and save as image."""
    plt.bar(scores.keys(), scores.values(), color="skyblue")
    plt.title("Candidate Competency Scores")
    plt.xlabel("Competency")
    plt.ylabel("Score (1-5)")
    plt.ylim(0, 5)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.savefig(filename, bbox_inches='tight')
    plt.close()

def generate_pdf_report(candidate_name, scores, profile_score, feedback, chart_file):
    """Generate PDF report for candidate."""
    pdf_filename = f"{candidate_name.replace(' ', '_')}_Report.pdf"
    doc = SimpleDocTemplate(pdf_filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(Paragraph("<b>Smart Competency Diagnostic Report</b>", styles["Title"]))
    story.append(Spacer(1, 0.3 * inch))

    # Candidate Name
    story.append(Paragraph(f"<b>Candidate:</b> {candidate_name}", styles["Normal"]))
    story.append(Spacer(1, 0.1 * inch))

    # Scores
    story.append(Paragraph("<b>Competency Scores:</b>", styles["Heading2"]))
    for competency, score in scores.items():
        story.append(Paragraph(f"• {competency}: {score}/5", styles["Normal"]))
    story.append(Spacer(1, 0.2 * inch))

    # Final Score
    story.append(Paragraph(f"<b>Profile Score:</b> {profile_score:.2f}/5 ({(profile_score/5)*100:.2f}%)", styles["Normal"]))
    story.append(Spacer(1, 0.1 * inch))

    # Feedback
    story.append(Paragraph(f"<b>Recommendation:</b> {feedback}", styles["Normal"]))
    story.append(Spacer(1, 0.3 * inch))

    # Chart Image
    story.append(Paragraph("<b>Competency Breakdown Chart:</b>", styles["Heading2"]))
    story.append(Image(chart_file, width=4.5 * inch, height=3 * inch))

    doc.build(story)
    return pdf_filename

if __name__ == "__main__":
    print("\n📊 Smart Competency Diagnostic & Candidate Profile Score Calculator")
    print("You can evaluate multiple candidates in one go!\n")

    weights = {
        "Technical": 50,
        "SoftSkills": 30,
        "Behavioral": 20
    }

    while True:
        candidate_name = input("Enter Candidate Name (or type 'exit' to finish): ").strip()
        if candidate_name.lower() == "exit":
            print("\n✅ All candidates processed. Reports generated.")
            break

        scores = {}
        for competency in weights:
            while True:
                try:
                    value = float(input(f"Enter {competency} score (1-5): "))
                    if 1 <= value <= 5:
                        scores[competency] = value
                        break
                    else:
                        print("⚠️ Please enter a value between 1 and 5.")
                except ValueError:
                    print("⚠️ Invalid input. Enter a numeric value between 1 and 5.")

        profile_score = calculate_profile_score(scores, weights)
        feedback = get_feedback(profile_score)

        print(f"\nCandidate Profile Score: {profile_score:.2f}/5 ({(profile_score/5)*100:.2f}%)")
        print(feedback)

        # Create chart & PDF report for candidate
        chart_file = f"{candidate_name.replace(' ', '_')}_chart.png"
        create_chart(scores, chart_file)
        pdf_report = generate_pdf_report(candidate_name, scores, profile_score, feedback, chart_file)

        print(f"📄 PDF Report Generated: {pdf_report}\n")
        print("-" * 60)
