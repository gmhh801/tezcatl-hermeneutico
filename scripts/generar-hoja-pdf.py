#!/usr/bin/env python3
"""
Generador de hojas de trabajo imprimibles (PDF vectorial en PangoCairo)
para la metodología Tēzcatl Hermenéutico.

Licencia: MIT (ver LICENSE-CODE en la raíz del repositorio).

Uso:
    python3 generar-hoja-pdf.py entrada.json salida.pdf

Esquema mínimo de entrada.json:
{
  "kicker": "HOJA DE TRABAJO · TĒZCATL HERMENÉUTICO",
  "title": "Título del proyecto",
  "meta": "Autor · Afiliación · Fecha",
  "footer_left": "Título breve · Hoja de trabajo (v0.1-organico)",
  "qa_section": {
    "num": "00",
    "title": "Meta-preguntas reconstruidas · Tus audios como respuestas",
    "subtitle": "Descripción breve",
    "items": [
      {
        "code": "[P1]",
        "question": "¿Pregunta implícita?",
        "audio_label": "Audio 01 · YYYY-MM-DD",
        "answer": "Transcripción literal exacta...",
        "refs_hint": "[C-01] Referencia corta"
      }
    ],
    "notes_heading": "Notas rápidas al releer tus respuestas:",
    "notes_lines": 8
  },
  "quote_sections": [
    {
      "num": "01",
      "title": "Bloque de fuentes",
      "subtitle": "Verificadas directamente contra documentos primarios",
      "new_page_before": true,
      "groups": [
        {
          "subhead": "Subgrupo opcional (puede omitirse)",
          "quotes": [
            {
              "tag": "[C-01]",
              "ref": "Autor (Año), p. XX",
              "markup": "«Texto literal con <b>negritas</b> o <i>cursivas</i> opcionales.»",
              "note": "Nota opcional"
            }
          ]
        }
      ]
    }
  ],
  "notes_section": {
    "num": "02",
    "title": "Espacio para notas a mano",
    "subtitle": "Guion libre para la siguiente grabación",
    "lines": 9
  },
  "bibliography": {
    "num": "03",
    "title": "Referencias bibliográficas completas (Chicago 17.ª ed.)",
    "subtitle": "Verificadas directamente",
    "items": [
      "Apellido, Nombre. <i>Título de la obra</i>. Ciudad: Editorial, Año."
    ]
  }
}
"""

import html
import json
import pathlib
import sys
import cairo
import gi

gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Pango, PangoCairo

PAGE_W = 612.0  # US Letter (8.5 in)
PAGE_H = 792.0  # US Letter (11.0 in)
ML = 50.0
MR = 50.0
MT = 44.0
MB = 46.0
CW = PAGE_W - ML - MR

C_ACCENT = (0.16, 0.27, 0.42)
C_RULE = (0.80, 0.83, 0.87)
C_BOX_BG = (0.965, 0.97, 0.98)
C_QUOTE_BAR = (0.28, 0.40, 0.56)


class DocBuilder:
    def __init__(self, out_path, footer_left):
        self.surface = cairo.PDFSurface(str(out_path), PAGE_W, PAGE_H)
        self.cr = cairo.Context(self.surface)
        self.footer_left = footer_left
        self.page_num = 1
        self.y = MT

    def finish_page_footer(self):
        cr = self.cr
        cr.save()
        cr.set_source_rgb(*C_RULE)
        cr.set_line_width(0.6)
        cr.move_to(ML, PAGE_H - MB + 12)
        cr.line_to(PAGE_W - MR, PAGE_H - MB + 12)
        cr.stroke()

        layout = PangoCairo.create_layout(cr)
        layout.set_width(int((CW - 65) * Pango.SCALE))
        layout.set_font_description(Pango.FontDescription("Inter 7.2"))
        layout.set_markup(f'<span foreground="#616975">{html.escape(self.footer_left)}</span>')
        cr.move_to(ML, PAGE_H - MB + 16)
        PangoCairo.show_layout(cr, layout)

        p_layout = PangoCairo.create_layout(cr)
        p_layout.set_width(int(CW * Pango.SCALE))
        p_layout.set_alignment(Pango.Alignment.RIGHT)
        p_layout.set_font_description(Pango.FontDescription("Inter 7.2"))
        p_layout.set_markup(f'<span foreground="#616975">Pág. {self.page_num}</span>')
        cr.move_to(ML, PAGE_H - MB + 16)
        PangoCairo.show_layout(cr, p_layout)
        cr.restore()

    def new_page(self):
        self.finish_page_footer()
        self.surface.show_page()
        self.page_num += 1
        self.y = MT

    def ensure_space(self, needed_h):
        if self.y + needed_h > PAGE_H - MB:
            self.new_page()

    def make_layout(self, markup, font_desc, width, spacing_pt=2.2, justify=False):
        layout = PangoCairo.create_layout(self.cr)
        layout.set_width(int(width * Pango.SCALE))
        layout.set_wrap(Pango.WrapMode.WORD_CHAR)
        layout.set_font_description(Pango.FontDescription(font_desc))
        layout.set_spacing(int(spacing_pt * Pango.SCALE))
        if justify:
            layout.set_justify(True)
        layout.set_markup(markup)
        _, logical = layout.get_pixel_extents()
        return layout, logical.height

    def draw_title_block(self, kicker, title, meta):
        cr = self.cr
        k_lay, kh = self.make_layout(
            f'<span foreground="#29456b" letter_spacing="1200"><b>{html.escape(kicker)}</b></span>',
            "Inter 7.8",
            CW,
            spacing_pt=1,
        )
        cr.move_to(ML, self.y)
        PangoCairo.show_layout(cr, k_lay)
        self.y += kh + 5

        t_lay, th = self.make_layout(
            f'<span foreground="#1c1f24"><b>{html.escape(title)}</b></span>',
            "Noto Serif Display 17.5",
            CW,
            spacing_pt=2,
        )
        cr.move_to(ML, self.y)
        PangoCairo.show_layout(cr, t_lay)
        self.y += th + 5

        m_lay, mh = self.make_layout(
            f'<span foreground="#5a6270">{html.escape(meta)}</span>',
            "Inter 7.8",
            CW,
            spacing_pt=1,
        )
        cr.move_to(ML, self.y)
        PangoCairo.show_layout(cr, m_lay)
        self.y += mh + 7

        cr.set_source_rgb(*C_ACCENT)
        cr.set_line_width(1.6)
        cr.move_to(ML, self.y)
        cr.line_to(PAGE_W - MR, self.y)
        cr.stroke()
        self.y += 10

    def draw_section(self, num_label, title, subtitle=None):
        need = 44 if subtitle else 34
        self.ensure_space(need + 115)
        self.y += 4
        cr = self.cr
        s_lay, sh = self.make_layout(
            f'<span foreground="#29456b"><b>{html.escape(num_label)}</b></span>  <span foreground="#1c1f24"><b>{html.escape(title)}</b></span>',
            "Inter 10.8",
            CW,
            spacing_pt=1.5,
        )
        cr.move_to(ML, self.y)
        PangoCairo.show_layout(cr, s_lay)
        self.y += sh + 3

        if subtitle:
            sub_lay, subh = self.make_layout(
                f'<span foreground="#5a6270"><i>{html.escape(subtitle)}</i></span>',
                "Noto Serif 8.4",
                CW,
                spacing_pt=1.5,
            )
            cr.move_to(ML, self.y)
            PangoCairo.show_layout(cr, sub_lay)
            self.y += subh + 4

        cr.set_source_rgb(*C_RULE)
        cr.set_line_width(0.75)
        cr.move_to(ML, self.y)
        cr.line_to(PAGE_W - MR, self.y)
        cr.stroke()
        self.y += 8

    def draw_subhead(self, text):
        self.ensure_space(36)
        lay, h = self.make_layout(
            f'<span foreground="#29456b"><b>{html.escape(text)}</b></span>',
            "Inter 8.9",
            CW,
            spacing_pt=1.5,
        )
        self.cr.move_to(ML, self.y)
        PangoCairo.show_layout(self.cr, lay)
        self.y += h + 5

    def draw_qa_block(self, code, question, audio_label, answer, refs_hint=None):
        pad_x = 11.0
        pad_y = 7.0
        inner_w = CW - 2 * pad_x

        q_lay, qh = self.make_layout(
            f'<span foreground="#29456b"><b>{html.escape(code)}</b></span>  <span foreground="#1c1f24"><b>{html.escape(question)}</b></span>',
            "Inter 8.6",
            inner_w,
            spacing_pt=1.6,
        )
        lbl_lay, lh = self.make_layout(
            f'<span foreground="#5a6270"><b>Tu respuesta ({html.escape(audio_label)}):</b></span>',
            "Inter 7.8",
            inner_w,
            spacing_pt=1.0,
        )
        a_lay, ah = self.make_layout(
            f'<span foreground="#22262c">«{html.escape(answer)}»</span>',
            "Noto Serif 8.5",
            inner_w,
            spacing_pt=1.8,
            justify=True,
        )
        r_lay, rh = (None, 0)
        if refs_hint:
            r_lay, rh = self.make_layout(
                f'<span foreground="#29456b"><i>Citas verificadas vinculadas:</i></span> <span foreground="#4b5260">{html.escape(refs_hint)}</span>',
                "Inter 7.6",
                inner_w,
                spacing_pt=1.2,
            )

        box_h = pad_y * 2 + qh + 5 + lh + 2 + ah + (5 + rh if r_lay else 0)
        self.ensure_space(box_h + 7)

        cr = self.cr
        cr.save()
        cr.set_source_rgb(*C_BOX_BG)
        cr.rectangle(ML, self.y, CW, box_h)
        cr.fill()
        cr.set_source_rgb(*C_QUOTE_BAR)
        cr.rectangle(ML, self.y, 2.5, box_h)
        cr.fill()
        cr.restore()

        cy = self.y + pad_y
        cr.move_to(ML + pad_x, cy)
        PangoCairo.show_layout(cr, q_lay)
        cy += qh + 5
        cr.move_to(ML + pad_x, cy)
        PangoCairo.show_layout(cr, lbl_lay)
        cy += lh + 2
        cr.move_to(ML + pad_x, cy)
        PangoCairo.show_layout(cr, a_lay)
        if r_lay:
            cy += ah + 5
            cr.move_to(ML + pad_x, cy)
            PangoCairo.show_layout(cr, r_lay)

        self.y += box_h + 8

    def draw_quote(self, tag, ref_short, quote_markup, note=None):
        bar_x = ML + 4
        text_x = ML + 14
        text_w = CW - 14

        h_lay, hh = self.make_layout(
            f'<span foreground="#29456b"><b>{html.escape(tag)}</b></span>  <span foreground="#4b5260">{html.escape(ref_short)}</span>',
            "Inter 8.1",
            text_w,
            spacing_pt=1.2,
        )
        q_lay, qh = self.make_layout(
            f'<span foreground="#1c1f24">{quote_markup}</span>',
            "Noto Serif 8.9",
            text_w,
            spacing_pt=2.1,
            justify=True,
        )
        n_lay, nh = (None, 0)
        if note:
            n_lay, nh = self.make_layout(
                f'<span foreground="#5a6270"><i>{html.escape(note)}</i></span>',
                "Inter 7.7",
                text_w,
                spacing_pt=1.4,
            )

        total_h = hh + 2.5 + qh + (3 + nh if n_lay else 0)
        self.ensure_space(total_h + 10)

        cr = self.cr
        cr.save()
        cr.set_source_rgb(*C_RULE)
        cr.set_line_width(1.6)
        cr.move_to(bar_x, self.y + 1)
        cr.line_to(bar_x, self.y + total_h - 1)
        cr.stroke()
        cr.restore()

        cy = self.y
        cr.move_to(text_x, cy)
        PangoCairo.show_layout(cr, h_lay)
        cy += hh + 2.5
        cr.move_to(text_x, cy)
        PangoCairo.show_layout(cr, q_lay)
        if n_lay:
            cy += qh + 3
            cr.move_to(text_x, cy)
            PangoCairo.show_layout(cr, n_lay)

        self.y += total_h + 9

    def draw_dotted_lines(self, heading=None, num_lines=9):
        line_gap = 20.5
        if heading:
            self.y += 4
            lay, h = self.make_layout(
                f'<span foreground="#29456b"><b>{html.escape(heading)}</b></span>',
                "Inter 8.3",
                CW,
                spacing_pt=1.2,
            )
            self.cr.move_to(ML, self.y)
            PangoCairo.show_layout(self.cr, lay)
            self.y += h + 4

        cr = self.cr
        cr.save()
        cr.set_source_rgb(0.83, 0.86, 0.90)
        cr.set_line_width(0.6)
        cr.set_dash([2.0, 2.5])
        drawn = 0
        for i in range(num_lines):
            ly = self.y + (i + 1) * line_gap
            if ly > PAGE_H - MB - 4:
                break
            cr.move_to(ML, ly)
            cr.line_to(PAGE_W - MR, ly)
            cr.stroke()
            drawn += 1
        cr.restore()
        self.y += drawn * line_gap + 6

    def draw_bib_item(self, markup):
        hang = 18.0
        lay, h = self.make_layout(
            f'<span foreground="#22262c">{markup}</span>',
            "Noto Serif 8.2",
            CW - hang,
            spacing_pt=1.8,
        )
        self.ensure_space(h + 6)
        b_lay, _ = self.make_layout('<span foreground="#29456b">•</span>', "Inter 8.5", 14)
        self.cr.move_to(ML, self.y)
        PangoCairo.show_layout(self.cr, b_lay)
        self.cr.move_to(ML + 12, self.y)
        PangoCairo.show_layout(self.cr, lay)
        self.y += h + 5

    def save(self):
        self.finish_page_footer()
        self.surface.finish()


def build_from_json(in_json, out_pdf):
    data = json.loads(pathlib.Path(in_json).read_text(encoding="utf-8"))
    doc = DocBuilder(out_pdf, data.get("footer_left", data["title"]))
    doc.draw_title_block(
        data.get("kicker", "HOJA DE TRABAJO · TĒZCATL HERMENÉUTICO"),
        data["title"],
        data.get("meta", ""),
    )

    qa = data.get("qa_section")
    if qa:
        doc.draw_section(qa.get("num", "00"), qa["title"], qa.get("subtitle"))
        for item in qa.get("items", []):
            doc.draw_qa_block(
                item["code"],
                item["question"],
                item["audio_label"],
                item["answer"],
                item.get("refs_hint"),
            )
        if qa.get("notes_lines"):
            doc.draw_dotted_lines(qa.get("notes_heading"), qa["notes_lines"])

    for sec in data.get("quote_sections", []):
        if sec.get("new_page_before"):
            doc.new_page()
        doc.draw_section(sec["num"], sec["title"], sec.get("subtitle"))
        for grp in sec.get("groups", []):
            if grp.get("subhead"):
                doc.draw_subhead(grp["subhead"])
            for q in grp.get("quotes", []):
                doc.draw_quote(q["tag"], q["ref"], q["markup"], q.get("note"))

    ns = data.get("notes_section")
    if ns:
        lines = ns.get("lines", 9)
        doc.ensure_space(40 + lines * 20.5)
        doc.draw_section(ns["num"], ns["title"], ns.get("subtitle"))
        doc.draw_dotted_lines(None, lines)

    bib = data.get("bibliography")
    if bib:
        doc.draw_section(bib["num"], bib["title"], bib.get("subtitle"))
        for item in bib.get("items", []):
            doc.draw_bib_item(item)

    doc.save()
    print(f"PDF generado: {out_pdf} ({doc.page_num} páginas)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Uso: {sys.argv[0]} <entrada.json> <salida.pdf>", file=sys.stderr)
        sys.exit(1)
    build_from_json(sys.argv[1], sys.argv[2])
