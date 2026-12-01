import sys
from pathlib import Path
import pymupdf

BASE = Path(__file__).parent
INPUT = BASE / "Cutted"
OUTPUT = BASE / "Merged"

# Hver gruppe: output-navn -> noter (først) og opgaver (bagefter)
GROUPS = {
    "Differentialligninger": {
        "noter": ["Dagsnoter _A4.pdf"],
        "opgaver": ['Opgaver_A4.pdf'],
    },
    # "Komplekse tal": {
    #     "noter": [
    #         "Komplekse tal_A4.pdf",
    #         "Dagsnoter komplekse tal og polynomier_A4.pdf",
    #     ],
    #     "opgaver": [
    #         "Komplekse tal opgaver lille dag_A4.pdf",
    #         "Opgaver komplekse tal og polynomier lille dag_A4.pdf",
    #         "Opgaver komplekse tal og polynomier store dag_A4.pdf",
    #         "Opgaver komplekse tl - opgaver_A4.pdf",
    #     ],
    # },
    # "Divisionsalgoritme og induktion": {
    #     "noter": ["Divisionsalgoritme og induktion_A4.pdf"],
    #     "opgaver": ["Divisionslgoritne og induktion - opgaver_A4.pdf"],
    # },
    # "Egenværdi og diagonalisering": {
    #     "noter": ["Egenværdi og diagonalisering_A4.pdf"],
    #     "opgaver": ["Egenværdi og diagonalisering - opgaver_A4.pdf"],
    # },
    # "Lineære afbildninger": {
    #     "noter": ["Lineære afbildninger_A4.pdf"],
    #     "opgaver": ["Lineære afbildninger opgaver_A4.pdf"],
    # },
    # "Matrixalgebra og vektorer": {
    #     "noter": ["Matrixalgebra og vektore_A4.pdf"],
    #     "opgaver": ["Matrixalgebra og vektore opgver_A4.pdf"],
    # },
    # "Mere om vektorer og matricer": {
    #     "noter": ["Mere om vektore og matricer_A4.pdf"],
    #     "opgaver": ["Mere om vekore og matricer opgaver_A4.pdf"],
    # },
    # "Mængder og funktioner": {
    #     "noter": ["Mængder og funktioner_A4.pdf"],
    #     "opgaver": [
    #         "Opgaver lille dag mængder og funktioner_A4.pdf",
    #         "Opgaver store dag mængder og funktioner_A4.pdf",
    #     ],
    # },
    # "Systemer af lineære ligninger": {
    #     "noter": ["Systemer af lineære ligninger_A4.pdf"],
    #     "opgaver": ["Systemer af lineære ligninger opgaver_A4.pdf"],
    # },
    # "Udsagnslogik": {
    #     "noter": ["Udsagnslogik_A4.pdf"],
    #     "opgaver": ["Udsagnslogik opgaver_A4.pdf"],
    # },
    # "Vektorrum": {
    #     "noter": ["Vektorrum_A4.pdf"],
    #     "opgaver": ["Vektorrum opgaver_A4.pdf"],
    # },
}


def main():
    if not INPUT.exists():
        print(f"Mappen findes ikke: {INPUT}")
        return 1
    OUTPUT.mkdir(exist_ok=True)

    filer_i_cutted = sorted(p.name for p in INPUT.glob("*.pdf"))
    filer_i_grupper = [f for dele in GROUPS.values() for f in dele["noter"] + dele["opgaver"]]

    ikke_med = [f for f in filer_i_cutted if f not in filer_i_grupper]
    mangler = [f for f in filer_i_grupper if f not in filer_i_cutted]

    if ikke_med or mangler:
        if ikke_med:
            print("Disse filer i Cutted er ikke med i GROUPS:")
            for f in ikke_med:
                print(f"  {f}")
        if mangler:
            print("Disse filer i GROUPS findes ikke i Cutted:")
            for f in mangler:
                print(f"  {f}")
        print("\nIngenting er merget. Ret GROUPS og kør igen.")
        return 1

    for navn, dele in GROUPS.items():
        out = pymupdf.open()
        for filnavn in dele["noter"] + dele["opgaver"]:
            with pymupdf.open(INPUT / filnavn) as doc:
                out.insert_pdf(doc)

        dst = OUTPUT / f"{navn}.pdf"
        out.save(dst, garbage=4, deflate=True)
        print(f"OK: {dst.name} ({len(dele['noter'])} noter, {len(dele['opgaver'])} opgavefiler)")

    print(f"\nFærdig: {len(GROUPS)} PDF'er. Output: {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())