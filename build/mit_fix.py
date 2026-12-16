# -*- coding: utf-8 -*-
"""Kleine Ergaenzungen zum MiT-Word-Baukasten."""
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import RGBColor
from docx.text.run import Run as _Run
import copy
import mit_brand as B

C = lambda h: RGBColor.from_string(h)


def nosplit(table):
    """Verhindert, dass eine Tabellenzeile ueber den Seitenumbruch bricht."""
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.insert(0, OxmlElement("w:cantSplit"))
    return table


def mark_placeholders(table):
    """Setzt jeden Textteil in eckigen Klammern rot kursiv, auch mitten im Satz."""
    import re
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in list(p.runs):
                    txt = r.text
                    if "[" not in txt:
                        continue
                    teile = [t for t in re.split(r"(\[[^\]]*\])", txt) if t != ""]
                    if len(teile) == 1 and teile[0] == txt and not txt.startswith("["):
                        continue
                    r.text = teile[0]
                    if teile[0].startswith("["):
                        r.font.color.rgb = C(B.RED)
                        r.font.italic = True
                    anker = r._r
                    for t in teile[1:]:
                        neu = copy.deepcopy(r._r)
                        anker.addnext(neu)
                        anker = neu
                        run = _Run(neu, p)
                        run.text = t
                        if t.startswith("["):
                            run.font.color.rgb = C(B.RED)
                            run.font.italic = True
                        else:
                            run.font.color.rgb = C(B.GREY_DARK)
                            run.font.italic = False
    return table


def band(d, text, prefix=None, dark=True):
    """d.band, aber ohne Seitenumbruch mitten im Band."""
    return nosplit(d.band(text, prefix=prefix, dark=dark))


def keep_together(table):
    """Haelt eine Tabelle auf einer Seite: alle Zeilen ausser der letzten bekommen
    keepNext, dazu die Ueberschrift davor. Wirkt nur, wenn die Tabelle auf eine
    Seite passt; ist sie laenger, bricht sie wie bisher."""
    nosplit(table)
    zeilen = table.rows
    for row in zeilen[:-1]:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.keep_with_next = True
    # Absatz unmittelbar vor der Tabelle, meist die Ueberschrift
    vor = table._tbl.getprevious()
    if vor is not None and vor.tag == qn("w:p"):
        pPr = vor.find(qn("w:pPr"))
        if pPr is None:
            pPr = OxmlElement("w:pPr"); vor.insert(0, pPr)
        if pPr.find(qn("w:keepNext")) is None:
            pPr.append(OxmlElement("w:keepNext"))
    return table
