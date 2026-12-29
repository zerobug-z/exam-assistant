from importlib import readers
from pydoc import pager

from anyio.streams import file
from pypdf import PdfReader


def extract_text(file):
    reader = PdfReader(file)
    pages = reader.pages
    text_list = []
    for page in pages:
        text_list.append(page.extract_text())

    return text_list

