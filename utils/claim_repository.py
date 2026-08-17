import os

CLAIMS_FOLDER = "claims"

def get_claims():

    claims = []

    if not os.path.exists(CLAIMS_FOLDER):
        return claims

    folders = sorted(os.listdir(CLAIMS_FOLDER))

    for folder in folders:

        folder_path = os.path.join(CLAIMS_FOLDER, folder)

        if os.path.isdir(folder_path):

            files = os.listdir(folder_path)

            pdf_count = len([f for f in files if f.lower().endswith(".pdf")])
            excel_count = len([f for f in files if f.lower().endswith((".xlsx", ".xls"))])
            word_count = len([f for f in files if f.lower().endswith((".docx", ".doc"))])

            claims.append({
                "Claim ID": folder,
                "PDF Files": pdf_count,
                "Excel Files": excel_count,
                "Word Files": word_count,
                "Total Files": len(files),
                "Folder Path": folder_path
            })

    return claims