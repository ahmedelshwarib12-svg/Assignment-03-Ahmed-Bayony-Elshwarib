from fpdf import FPDF


def main():
    name = input("Name: ").strip()
    make_shirtificate(name)


def make_shirtificate(name):

    pdf = FPDF(orientation="P", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()


    pdf.set_font("Helvetica", "B", 40)
    pdf.set_text_color(0, 0, 0)
    pdf.set_y(20)
    pdf.cell(0, 20, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")


    shirt_width = 190
    pdf.image("shirtificate.png", x=(210 - shirt_width) / 2, y=60, w=shirt_width)


    pdf.set_font("Helvetica", "B", 32)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(140)
    pdf.cell(0, 15, name, align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
