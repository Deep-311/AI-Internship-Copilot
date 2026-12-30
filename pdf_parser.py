from pypdf import PdfReader
from io import BytesIO


MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_PAGES = 20


def extract_pdf_text(pdf_file):

    if not isinstance(pdf_file, bytes):
        raise ValueError("PDF input must be bytes.")

    if not pdf_file:
        raise ValueError("The uploaded PDF is empty.")

    if len(pdf_file) > MAX_FILE_SIZE:
        raise ValueError("PDF file must be smaller than or equal to 5 MB.")

    try:
        reader = PdfReader(BytesIO(pdf_file))

        if reader.is_encrypted:
            raise ValueError(
                "Password-protected PDFs are not supported."
            )

        if len(reader.pages) > MAX_PAGES:
            raise ValueError(
                "PDF must contain no more than 20 pages."
            )

        extracted_pages = []

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                extracted_pages.append(page_text)

        extracted_text = "\n".join(extracted_pages).strip()

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            "Unable to read the uploaded PDF."
        ) from error

    if not extracted_text:
        raise ValueError(
            "No readable text found. Please upload a text-based PDF."
        )

    return extracted_text