from dataclasses import dataclass

@dataclass
class Chunk:

    text: str
    page_number: int

def split_page_text(page_list:list)-> list:
    chunks = []
    for i,page in enumerate(page_list,1):
        page = page.strip()
        if not page:
            continue

        chunk = Chunk(page,i)
        chunks.append(chunk)
    return chunks

