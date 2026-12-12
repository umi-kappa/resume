"""Export the resume's validated presentation HTML to editable Word elements."""
import argparse
import base64
from collections import Counter
from copy import deepcopy
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Mm, Pt, RGBColor
from lxml import html
from PIL import Image


def element(tag, **attrs):
    node = OxmlElement('w:' + tag)
    for key, value in attrs.items():
        node.set(qn('w:' + key), str(value))
    return node


def list_numbering(doc, ordered, start=1):
    """Give each HTML list a native Word numbering instance with nine levels."""
    numbering = doc.part.numbering_part.element
    abstract_id = max(int(n.get(qn('w:abstractNumId'))) for n in numbering.findall(qn('w:abstractNum'))) + 1
    abstract = element('abstractNum', abstractNumId=abstract_id)
    abstract.append(element('multiLevelType', val='multilevel'))
    for depth in range(9):
        level = element('lvl', ilvl=depth)
        level.append(element('start', val=start))
        level.append(element('numFmt', val='decimal' if ordered else 'bullet'))
        level.append(element('lvlText', val=f'%{depth + 1}.' if ordered else '•'))
        level.append(element('lvlJc', val='left'))
        level.append(element('suff', val='tab'))
        props = element('pPr')
        left = Mm(4 * (depth + 1)).twips
        tabs = element('tabs')
        tabs.append(element('tab', val='num', pos=left))
        props.append(tabs)
        props.append(element('ind', left=left, hanging=Mm(4).twips))
        level.append(props)
        abstract.append(level)
    first_num = numbering.find(qn('w:num'))
    numbering.insert(list(numbering).index(first_num), abstract)
    return numbering.add_num(abstract_id).numId


def export(repo, output, node):
    js = '''
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const root = process.argv[1];
const { renderResume } = await import(pathToFileURL(root + '/scripts/resume-html.mjs'));
console.log(JSON.stringify(renderResume(readFileSync(root + '/README.md', 'utf8'),
  JSON.parse(readFileSync(root + '/pdf/config.json', 'utf8')))));
'''
    result = subprocess.run([node, '--input-type=module', '-e', js, str(repo)],
                            check=True, capture_output=True, text=True)
    data = json.loads(result.stdout)
    root = html.fromstring(data['body'])
    doc = Document()
    doc.core_properties.title = data['title']
    doc.core_properties.author = ''
    doc.core_properties.last_modified_by = ''
    section = doc.sections[0]
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.top_margin, section.bottom_margin = Mm(14), Mm(16)
    section.left_margin = section.right_margin = Mm(18)
    for grid in section._sectPr.findall(qn('w:docGrid')):
        section._sectPr.remove(grid)
    for name in ['Normal', 'Title', *[f'Heading {i}' for i in range(1, 7)],
                 'List Bullet', 'List Number']:
        style = doc.styles[name]
        style.font.name = 'Yu Gothic'
        style.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), 'Yu Gothic')
        for attr in list(style.element.rPr.rFonts.attrib):
            if attr.endswith('Theme'):
                del style.element.rPr.rFonts.attrib[attr]
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.widow_control = True
        style.paragraph_format.line_spacing = Pt(15) if name != 'Title' else 1.05
        style.paragraph_format.space_after = Pt(3)
        style.element.get_or_add_pPr().append(element('snapToGrid', val=0))
    for border in doc.styles.element.xpath('.//w:pBdr'):
        border.getparent().remove(border)
    doc.styles['Normal'].font.size = Pt(9.5)
    doc.styles['Title'].font.size = Pt(17)
    doc.styles['Title'].font.bold = True
    for i, (size, before, after) in enumerate([
        (12, 12, 5), (10.5, 8, 3), (10.5, 8, 3),
        (10, 6, 3), (10, 6, 3), (10, 6, 3),
    ], 1):
        style = doc.styles[f'Heading {i}']
        style.font.size = Pt(size)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.15
        style.paragraph_format.keep_with_next = True

    def inline(src, p, bold=False, italic=False, strike=False):
        def text(value):
            if value:
                r = p.add_run(value)
                # Unmarked text inherits its paragraph style, including heading bold.
                r.bold, r.italic, r.font.strike = bold or None, italic or None, strike or None
        text(src.text)
        for child in src:
            tag = child.tag
            if tag in ('strong', 'em', 's', 'code'):
                inline(child, p, bold or tag == 'strong', italic or tag == 'em', strike or tag == 's')
            elif tag == 'a':
                link = OxmlElement('w:hyperlink')
                href = child.get('href')
                if href.startswith('#'):
                    link.set(qn('w:anchor'), href[1:])
                else:
                    link.set(qn('r:id'), p.part.relate_to(href, RT.HYPERLINK, is_external=True))
                start = len(p._p)
                inline(child, p, bold, italic, strike)
                for run in list(p._p)[start:]:
                    props = run.find(qn('w:rPr'))
                    if props is None:
                        props = element('rPr')
                        run.insert(0, props)
                    props.append(element('color', val='175A8A'))
                    props.append(element('u', val='single'))
                    link.append(run)
                p._p.append(link)
            elif tag == 'span':
                inline(child, p, bold, italic, strike)
            elif tag == 'br':
                p.add_run().add_break()
            elif tag == 'img':
                raw = base64.b64decode(child.get('src').split(',', 1)[1])
                with Image.open(BytesIO(raw)) as image:
                    width, height = image.size
                scale = min(60 / width, 38 / height)
                picture = p.add_run().add_picture(BytesIO(raw), width=Mm(width * scale), height=Mm(height * scale))
                picture._inline.docPr.set('descr', child.get('alt', ''))
            else:
                raise ValueError(f'Unsupported inline element: {tag}')
            text(child.tail)

    def style_cell(cell, fill=None, padding=65):
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        props = cell._tc.get_or_add_tcPr()
        margins = element('tcMar')
        borders = element('tcBorders')
        for side in ('top', 'left', 'bottom', 'right'):
            margins.append(element(side, w=padding, type='dxa'))
            borders.append(element(side, val='single', sz=4, color='808080'))
        props.append(borders)
        if fill:
            props.append(element('shd', fill=fill))
        props.append(margins)

    def blocks(src, parent, depth=0):
        for child in src:
            tag = child.tag
            if tag in ('main', 'header', 'section', 'div', 'dl'):
                if 'image-row' in child.get('class', ''):
                    p = parent.add_paragraph()
                    p.paragraph_format.line_spacing = 1.0
                    for image in child.iter('img'):
                        wrapper = html.Element('span')
                        wrapper.append(deepcopy(image))
                        inline(wrapper, p)
                else:
                    blocks(child, parent, depth)
            elif tag == 'dt':
                p = parent.add_paragraph()
                inline(child, p, bold=True)
                p.paragraph_format.keep_with_next = True
                p.paragraph_format.space_after = Pt(0)
            elif tag in ('p', 'dd', 'pre') or re.fullmatch(r'h[1-6]', tag):
                style = ('Title' if tag == 'h1' else f'Heading {int(tag[1]) - 1}') if tag.startswith('h') else None
                p = parent.add_paragraph(style=style)
                anchor = child.get('id')
                if anchor:
                    bookmark_id = int(anchor.removeprefix('heading'))
                    p._p.append(element('bookmarkStart', id=bookmark_id, name=anchor))
                inline(child, p)
                if child.xpath('.//img'):
                    p.paragraph_format.line_spacing = 1.0
                if anchor:
                    p._p.append(element('bookmarkEnd', id=bookmark_id))
                if tag == 'h1':
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.keep_with_next = True
                elif tag == 'h2':
                    border = element('pBdr')
                    border.append(element('bottom', val='single', sz=6, space=3, color='555555'))
                    p._p.get_or_add_pPr().append(border)
                if child.get('class') == 'before-images':
                    p.paragraph_format.keep_with_next = True
                if child.get('class') == 'lead-in':
                    p.paragraph_format.keep_with_next = True
                if tag == 'p' and len(child) == 1 and child[0].tag == 'strong' and ''.join(child.itertext()).strip() == ''.join(child[0].itertext()).strip():
                    p.paragraph_format.space_before = Pt(10)
                    p.paragraph_format.space_after = Pt(4)
                    p.paragraph_format.keep_with_next = True
                    for run in p.runs:
                        run.font.size = Pt(10.5)
                if tag == 'p' and child.xpath('ancestor::header'):
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.keep_with_next = True
            elif tag in ('ul', 'ol'):
                if depth > 8:
                    raise ValueError('Word lists support at most nine levels')
                num_id = list_numbering(doc, tag == 'ol', int(child.get('start', '1')))
                for li in child:
                    if li.tag != 'li':
                        raise ValueError('Expected list item')
                    p = parent.add_paragraph(style='List Number' if tag == 'ol' else 'List Bullet')
                    num_props = p._p.get_or_add_pPr().get_or_add_numPr()
                    num_props.get_or_add_ilvl().val = depth
                    num_props.get_or_add_numId().val = num_id
                    p.paragraph_format.left_indent = Mm(4 * (depth + 1))
                    p.paragraph_format.first_line_indent = Mm(-4)
                    group = html.Element('span')
                    group.text = li.text
                    for item in li:
                        if item.tag in ('ul', 'ol'):
                            if group.text or len(group):
                                inline(group, p)
                                group = html.Element('span')
                            wrapper = html.Element('div')
                            nested = deepcopy(item)
                            nested.tail = None
                            wrapper.append(nested)
                            blocks(wrapper, parent, depth + 1)
                            if item.tail and item.tail.strip():
                                p = parent.add_paragraph()
                                p.paragraph_format.left_indent = Mm(4 * (depth + 1))
                                group.text = item.tail
                        elif item.tag == 'p':
                            if group.text or len(group):
                                inline(group, p)
                                group = html.Element('span')
                            if p.text.strip() or p._p.xpath('.//w:hyperlink|.//w:drawing'):
                                p = parent.add_paragraph()
                                p.paragraph_format.left_indent = Mm(4 * (depth + 1))
                            inline(item, p)
                        else:
                            group.append(deepcopy(item))
                    inline(group, p)
            elif tag == 'table':
                rows = child.xpath('./thead/tr|./tbody/tr|./tr')
                project = child.get('class') == 'project'
                count = 5 if project else len(rows[0])
                table = parent.add_table(rows=0, cols=count)
                table.autofit = False
                table.style = 'Table Grid'
                widths = [52, 122] if count == 2 else [174 / count] * count
                if child.get('class') == 'skills':
                    widths = [40, 33, 101]
                elif child.get('class') == 'companies':
                    widths = [55, 51, 68]
                elif project:
                    widths = [26, 63, 24, 33, 28]
                for col, width in zip(table.columns, widths):
                    col.width = Mm(width)
                for row in rows:
                    current = table.add_row()
                    cells = current.cells
                    repeat = row.getparent().tag == 'thead'
                    if repeat:
                        current._tr.get_or_add_trPr().append(element('tblHeader'))
                    # Keep each topic together without chaining consecutive table rows.
                    if row.get('class') != 'details' or row[0][0].tag.startswith('h') or row[0][0].get('class') == 'lead-in':
                        current._tr.get_or_add_trPr().append(element('cantSplit'))
                    if project and len(row) == 1 and row[0].get('colspan') == str(count):
                        cell = cells[0].merge(cells[-1])
                        cell.width = Mm(sum(widths))
                        style_cell(cell, 'E0E5E9' if repeat else None, padding=90)
                        # Replace Word's initial empty paragraph with native editable blocks.
                        cell._tc.remove(cell.paragraphs[0]._p)
                        blocks(row[0], cell)
                        first = cell.paragraphs[0].paragraph_format
                        first.space_before = Pt(0)
                        if not repeat:
                            first.keep_with_next = False
                        cell.paragraphs[-1].paragraph_format.space_after = Pt(0)
                        continue
                    if len(row) != count:
                        raise ValueError('Inconsistent table columns')
                    for index, (cell, source, width) in enumerate(zip(cells, row, widths)):
                        cell.width = Mm(width)
                        style_cell(cell, 'EFEFEF' if source.tag == 'th' else None)
                        paragraph = cell.paragraphs[0]
                        paragraph.paragraph_format.space_after = Pt(0)
                        paragraph.paragraph_format.line_spacing = 1.0
                        if project and (source.tag == 'th' or index == 0):
                            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        paragraph.paragraph_format.keep_with_next = source.tag == 'th'
                        inline(source, paragraph, bold=source.tag == 'th')
                        for run in paragraph.runs:
                            run.font.size = Pt(8.5 if project and index != 1 else 9)
                spacer = parent.add_paragraph()
                spacer.paragraph_format.line_spacing = Pt(6)
                spacer.paragraph_format.space_after = Pt(0)
            else:
                raise ValueError(f'Unsupported block element: {tag}')

    blocks(root, doc)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer._p.append(element('fldSimple', instr='PAGE'))
    # Native list markers live in numbering.xml, so body text matches the source.
    normalize = lambda s: re.sub(r'\s+', '', s)
    expected = ''.join(root.itertext())
    text_nodes = doc.element.body.xpath('.//w:t')
    actual = ''.join(t.text or '' for t in text_nodes)
    if normalize(actual) != normalize(expected):
        raise ValueError('Text preservation check failed')
    links = Counter()
    bookmarks = {b.get(qn('w:name')) for b in doc.element.body.xpath('.//w:bookmarkStart')}
    for link in doc.element.body.xpath('.//w:hyperlink'):
        anchor = link.get(qn('w:anchor'))
        if anchor and anchor not in bookmarks:
            raise ValueError(f'Missing bookmark: {anchor}')
        href = '#' + anchor if anchor else doc.part.rels[link.get(qn('r:id'))].target_ref
        links[href] += 1
    if links != Counter(a.get('href') for a in root.iter('a')):
        raise ValueError('Hyperlink preservation check failed')
    if len(doc.inline_shapes) != len(list(root.iter('img'))):
        raise ValueError('Image preservation check failed')
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    print(json.dumps({'output': str(output), 'paragraphs': len(doc.paragraphs),
                      'tables': len(doc.tables), 'images': len(doc.inline_shapes),
                      'links': len(links), 'text_check': 'passed'}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--node', required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    export(repo, (args.output or repo / 'output/word/resume.docx').resolve(), args.node)
