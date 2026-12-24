"""File jobs on whatever is selected in Finder. The model only picks the action; macOS does the work."""
import json, time, statistics as st
from typing import Annotated, Literal, Optional
import cactus
F=cactus.Field; D=lambda s: F(description=s)
def T(*trig): return cactus.tool(triggers=list(trig))
@T(r"^(zip|compress)\b(?!.*\b(photo|image|picture|pdf|video)s?\b)")
def zip_files(): "Zip or compress the selected files or folder into one zip archive."
@T(r"^unzip\b",r"^extract\b")
def unzip_file(): "Unzip or extract the selected archive."
@T(r"\b(smaller|shrink|compress|reduce)\b.*\b(photo|image|picture|pdf|video|size)s?\b",r"\bmake (it|this) smaller\b")
def shrink_file(target_size: Annotated[Optional[str],D("size limit, e.g. 2 MB")]=None): "Make the selected photo, PDF or video smaller in file size."
@T(r"\b(to|into|as|a) (a )?pdf\b")
def convert_to_pdf(): "Turn the selected file into a PDF."
@T(r"\b(to|into|as) (a |an )?(jpe?g|png|heic|mp3|mp4|word|text)\b")
def convert_format(format: Annotated[Literal["jpg","png","heic","mp3","mp4","word","text"],D("file type to change to")]): "Change the selected file to another file type."
@T(r"^(merge|combine|join)\b")
def merge_pdfs(): "Merge or combine the selected PDFs into one PDF."
@T(r"^rename\b")
def rename_file(new_name: Annotated[str,D("the new name, the words after 'to'")]): "Rename the selected file."
@T(r"\b(copy|get|grab|pull) (the )?text\b")
def copy_text_from_file(): "Copy the text out of the selected image or PDF."
TOOLS=[zip_files,unzip_file,shrink_file,convert_to_pdf,convert_format,merge_pdfs,rename_file,copy_text_from_file]
C=[("plain",*x) for x in [("compress this file","zip_files"),("zip these","zip_files"),("zip this folder","zip_files"),("unzip this","unzip_file"),("make it a pdf","convert_to_pdf"),("convert this to pdf","convert_to_pdf"),("save this as a pdf","convert_to_pdf"),
("make this photo smaller","shrink_file"),("compress this pdf","shrink_file"),("shrink this image to 2 MB","shrink_file","2"),("convert this to jpg","convert_format","jpg"),("turn this into a png","convert_format","png"),("merge these pdfs","merge_pdfs"),("combine these into one pdf","merge_pdfs"),("rename this to invoice march","rename_file","invoice march"),("copy the text from this image","copy_text_from_file")]]
C+=[("casual",*x) for x in [("pdf this","convert_to_pdf"),("squash this down a bit","shrink_file"),("this is too big to email","shrink_file"),("bundle these up so I can send them","zip_files"),("stick these pdfs together","merge_pdfs"),("I need this as a jpeg","convert_format","jpg"),("call this one final budget","rename_file","final budget"),("what does this screenshot say, I want to paste it","copy_text_from_file"),("open up this archive","unzip_file"),("the form only takes pdfs","convert_to_pdf")]]
C+=[("nothing",q,None) for q in ["delete this file","email this to Sam","what is in this file","this file is nice","print this","translate this document","don't zip this","upload this to drive"]]
if __name__=="__main__":
    ag=cactus.Cactus(tools=TOOLS); ag.complete("open Notes"); R={}; ms=[]; miss=[]; wrong=0
    for g,q,want,*val in C:
        ag.reset(); t=time.perf_counter(); r=ag.complete(q); ms.append((time.perf_counter()-t)*1000); c=r.get("function_calls") or []
        ok=(not c) if want is None else (len(c)==1 and c[0]["name"]==want and all(v in json.dumps(c[0].get("arguments") or {}).lower() for v in val))
        R.setdefault(g,[]).append(ok)
        if not ok: wrong+=bool(c); miss.append(f"  {g} | {q} -> {[(x['name'],x.get('arguments')) for x in c]} {round(r.get('confidence') or 0,2)}")
    print("FILE ACTIONS, 8 tools |",{g:f"{sum(v)}/{len(v)}" for g,v in R.items()},"| did a wrong thing:",wrong,"| ms median",round(st.median(ms)),"max",round(max(ms))); print("\n".join(miss))
