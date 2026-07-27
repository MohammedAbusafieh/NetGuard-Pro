from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from database import get_history
from datetime import datetime


def create_report():

    filename = "NetGuard_Security_Report.pdf"


    pdf = canvas.Canvas(
        filename,
        pagesize=letter
    )


    width, height = letter


    y = height - 50


    pdf.setFont(
        "Helvetica-Bold",
        18
    )


    pdf.drawString(
        50,
        y,
        "NetGuard Security Report"
    )


    y -= 40


    pdf.setFont(
        "Helvetica",
        12
    )


    pdf.drawString(
        50,
        y,
        f"Generated: {datetime.now()}"
    )


    y -= 40


    history = get_history()


    for row in history:


        if y < 80:

            pdf.showPage()

            y = height - 50



        pdf.drawString(
            50,
            y,
            f"IP: {row[1]}"
        )


        y -= 20


        pdf.drawString(
            50,
            y,
            f"Port: {row[2]}"
        )


        y -= 20


        pdf.drawString(
            50,
            y,
            f"Status: {row[3]}"
        )


        y -= 20


        pdf.drawString(
            50,
            y,
            f"Risk: {row[4]}"
        )


        y -= 40



    pdf.save()


    return filename