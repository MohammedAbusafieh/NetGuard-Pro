from openpyxl import Workbook
from database import get_history


def export_excel():


    wb = Workbook()


    ws = wb.active


    ws.title="Scan Results"


    ws.append(
        [
        "ID",
        "IP",
        "Port",
        "Status",
        "Risk"
        ]
    )


    for row in get_history():

        ws.append(row)



    wb.save(
        "NetGuard_Report.xlsx"
    )