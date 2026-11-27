import math
from pathlib import Path
import pymupdf

BASE = Path(__file__).parent
INPUT = BASE / 'To-cut'
OUTPUT = BASE / 'Cutted'

A4_W, A4_H = 595, 842   # A4 i punkter
MARGIN = 20             # hvid kant i punkter


def cut_pdf(src_path, dst_path):
    src = pymupdf.open(src_path)
    out = pymupdf.open()

    content_w = A4_W - 2 * MARGIN
    content_h = A4_H - 2 * MARGIN

    for page in src:
        rect = page.rect

        # Skaler siden så bredden passer på A4
        scale = content_w / rect.width
        # Hvor høj en del af originalsiden der kan være på én A4-side
        slice_h = content_h / scale

        top = rect.y0
        while top < rect.y1:
            bottom = min(top + slice_h, rect.y1)

            # Den del af originalsiden vi kopierer
            clip = pymupdf.Rect(rect.x0, top, rect.x1, bottom)
            # Hvor den del skal tegnes på den nye A4-side
            visible_h = (bottom - top) * scale
            target = pymupdf.Rect(MARGIN, MARGIN, MARGIN + content_w, MARGIN + visible_h)

            new_page = out.new_page(width=A4_W, height=A4_H)
            new_page.show_pdf_page(target, src, page.number, clip=clip)

            top = bottom

    out.save(dst_path, garbage=4, deflate=True)
    return src.page_count, out.page_count


def main():
    INPUT.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)

    files = sorted(p for p in INPUT.iterdir() if p.suffix.lower() == ".pdf")
    if not files:
        print(f"Ingen PDF-filer fundet. Læg dine PDF-filer i:\n{INPUT}")
        return

    for src in files:
        dst = OUTPUT / f"{src.stem}_A4.pdf"
        try:
            before, after = cut_pdf(src, dst)
            print(f"OK: {src.name}: {before} -> {after} sider")
        except Exception as error:
            print(f"FEJL: {src.name}: {error}")

    print(f"\nFærdig. Output: {OUTPUT}")


if __name__ == "__main__":
    main()