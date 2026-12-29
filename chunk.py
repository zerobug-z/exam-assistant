from dataclasses import dataclass
import re
@dataclass
class Chunk:

    text: str
    page_number: int

def split_page_text(page_list:list,maximum_length: int = 1000)-> list:
    chunks = []
    for i,page in enumerate(page_list,1):
        page = page.strip()
        if not page:
            continue
        sentences = split_page_into_sentences(page)
        list_of_chunks = group_sentences_into_chunks(sentences,maximum_length)
        for chunk in list_of_chunks:
            chunk_object = Chunk(chunk,i)
            chunks.append(chunk_object)
    return chunks



def split_page_into_sentences(txt:str)->list:
    sentences = re.split(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=[.?!])\s+', txt)
    return sentences



def group_sentences_into_chunks(sentences:list,maximum_length:int)->list:
    text = ""
    list_of_chunks = []

    for i,sentence in enumerate(sentences):
        if len(text+sentence) < maximum_length:
            text = text + " " + sentence
            text = text.strip()
            continue
        if text != "":
            list_of_chunks.append(text)
        text = sentences[i - 1] + " " + sentence
        if len(sentences[i-1]+" "+sentence) > maximum_length:
            text = sentence

    if text != "":
        list_of_chunks.append(text)

    return list_of_chunks


