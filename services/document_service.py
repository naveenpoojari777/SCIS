import os

SUPPORTED_FILES = (
    ".pdf",
    ".xlsx",
    ".xls",
    ".docx",
    ".doc"
)

def get_documents(claim_folder):

    documents = []

    if not os.path.exists(claim_folder):
        return documents

    for file in sorted(os.listdir(claim_folder)):

        path = os.path.join(claim_folder, file)

        if os.path.isfile(path):

            ext = os.path.splitext(file)[1].lower()

            if ext in SUPPORTED_FILES:

                size = round(os.path.getsize(path) / 1024, 2)

                documents.append({

                    "Document Name": file,

                    "Type": ext.replace(".", "").upper(),

                    "Size (KB)": size,

                    "Status": "Not Processed",

                    "Path": path

                })

    return documents