#!/usr/bin/env python3
"""
Read and annotate .docx files with Word-native comments.

Usage:
    python docx_review.py read <path.docx>
    python docx_review.py comment <input.docx> <output.docx> <comments.json>

Standard library only — no external dependencies.
"""

import json
import os
import re
import shutil
import sys
import tempfile
import zipfile
from copy import deepcopy
from datetime import datetime, timezone
from xml.etree import ElementTree as ET

# Word Open XML namespaces
NAMESPACES = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "w14": "http://schemas.microsoft.com/office/word/2010/wordml",
    "w15": "http://schemas.microsoft.com/office/word/2012/wordml",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
    "ct": "http://schemas.openxmlformats.org/package/2006/content-types",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

# Register all namespaces so ET doesn't invent ns0, ns1, etc.
for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)
# Also register the default namespace used by [Content_Types].xml and .rels
ET.register_namespace("", "http://schemas.openxmlformats.org/package/2006/content-types")


def _extract_paragraph_text(p_elem):
    """Extract all text from a <w:p> element, including nested runs."""
    texts = []
    for t in p_elem.iter(f'{{{NAMESPACES["w"]}}}t'):
        if t.text:
            texts.append(t.text)
    return "".join(texts)


def _get_all_paragraphs(root):
    """Get all <w:p> elements from the document body, including inside tables."""
    body = root.find(f'{{{NAMESPACES["w"]}}}body')
    if body is None:
        return []
    return list(body.iter(f'{{{NAMESPACES["w"]}}}p'))


def read_docx(path):
    """Extract and print numbered paragraphs from a .docx file."""
    with zipfile.ZipFile(path, "r") as zf:
        with zf.open("word/document.xml") as f:
            tree = ET.parse(f)

    root = tree.getroot()
    paragraphs = _get_all_paragraphs(root)

    for i, p in enumerate(paragraphs):
        text = _extract_paragraph_text(p).strip()
        # Print all paragraphs including empty ones (helps with index alignment)
        print(f"[{i}] {text}")


def _fix_xml_declaration(xml_bytes):
    """Post-process serialized XML to add standalone='yes' and normalize quotes."""
    text = xml_bytes.decode("utf-8")
    # Add standalone="yes" if not present
    if 'standalone=' not in text and '<?xml' in text:
        text = text.replace('?>', ' standalone="yes"?>', 1)
    return text.encode("utf-8")


def _next_comment_id(root):
    """Find the highest existing annotation ID in the document and return next available."""
    max_id = 0
    w_ns = NAMESPACES["w"]
    # Check commentRangeStart, commentRangeEnd, bookmarkStart, bookmarkEnd
    for tag in ["commentRangeStart", "commentRangeEnd", "bookmarkStart", "bookmarkEnd"]:
        for elem in root.iter(f'{{{w_ns}}}{tag}'):
            id_val = elem.get(f'{{{w_ns}}}id')
            if id_val is not None:
                try:
                    max_id = max(max_id, int(id_val))
                except ValueError:
                    pass
    return max_id + 1


def _build_comments_xml(comments_data, start_id):
    """Build a word/comments.xml tree from comment data."""
    w_ns = NAMESPACES["w"]
    r_ns = NAMESPACES["r"]
    mc_ns = NAMESPACES["mc"]
    w14_ns = NAMESPACES["w14"]

    # Root element with required namespace declarations
    comments_root = ET.Element(f'{{{w_ns}}}comments')
    comments_root.set(f'xmlns:r', r_ns)
    comments_root.set(f'xmlns:mc', mc_ns)
    comments_root.set(f'xmlns:w14', w14_ns)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    for i, c in enumerate(comments_data):
        comment_id = str(start_id + i)
        comment_elem = ET.SubElement(comments_root, f'{{{w_ns}}}comment')
        comment_elem.set(f'{{{w_ns}}}id', comment_id)
        comment_elem.set(f'{{{w_ns}}}author', "Legibility Reviewer")
        comment_elem.set(f'{{{w_ns}}}initials', "LR")
        comment_elem.set(f'{{{w_ns}}}date', now)

        # Comment body: a single paragraph with a run containing the text
        p = ET.SubElement(comment_elem, f'{{{w_ns}}}p')
        r = ET.SubElement(p, f'{{{w_ns}}}r')
        t = ET.SubElement(r, f'{{{w_ns}}}t')
        t.set("xml:space", "preserve")
        t.text = c["text"]

    return ET.ElementTree(comments_root)


def _insert_comment_refs(doc_root, paragraphs, comments_data, start_id):
    """Insert commentRangeStart/End and w:commentReference into document paragraphs."""
    w_ns = NAMESPACES["w"]

    for i, c in enumerate(comments_data):
        para_idx = c["paragraph"]
        comment_id = str(start_id + i)

        if para_idx < 0 or para_idx >= len(paragraphs):
            print(f"Warning: paragraph index {para_idx} out of range, skipping comment", file=sys.stderr)
            continue

        p = paragraphs[para_idx]

        # Insert commentRangeStart as the first child of the paragraph
        range_start = ET.Element(f'{{{w_ns}}}commentRangeStart')
        range_start.set(f'{{{w_ns}}}id', comment_id)
        p.insert(0, range_start)

        # Insert commentRangeEnd after the last run (before any sectPr if present)
        range_end = ET.Element(f'{{{w_ns}}}commentRangeEnd')
        range_end.set(f'{{{w_ns}}}id', comment_id)

        # Find a good insertion point — after the last <w:r> element
        last_run_idx = -1
        for idx, child in enumerate(p):
            if child.tag == f'{{{w_ns}}}r':
                last_run_idx = idx
        if last_run_idx >= 0:
            p.insert(last_run_idx + 1, range_end)
        else:
            p.append(range_end)

        # Insert a run with commentReference after the range end
        ref_run = ET.Element(f'{{{w_ns}}}r')
        rpr = ET.SubElement(ref_run, f'{{{w_ns}}}rPr')
        rstyle = ET.SubElement(rpr, f'{{{w_ns}}}rStyle')
        rstyle.set(f'{{{w_ns}}}val', "CommentReference")
        comment_ref = ET.SubElement(ref_run, f'{{{w_ns}}}commentReference')
        comment_ref.set(f'{{{w_ns}}}id', comment_id)

        # Insert the reference run right after commentRangeEnd
        range_end_idx = list(p).index(range_end)
        p.insert(range_end_idx + 1, ref_run)


def _ensure_content_type(zf_path, tmp_dir):
    """Ensure [Content_Types].xml includes the comments part."""
    ct_path = os.path.join(tmp_dir, "[Content_Types].xml")
    # Need to re-register the default namespace for Content_Types
    ET.register_namespace("", "http://schemas.openxmlformats.org/package/2006/content-types")

    tree = ET.parse(ct_path)
    root = tree.getroot()

    ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
    # Check if comments override already exists
    for override in root.findall(f'{{{ct_ns}}}Override'):
        if override.get("PartName") == "/word/comments.xml":
            return  # Already present

    override = ET.SubElement(root, f'{{{ct_ns}}}Override')
    override.set("PartName", "/word/comments.xml")
    override.set("ContentType", "application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml")

    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    xml_bytes = _fix_xml_declaration(xml_bytes)
    with open(ct_path, "wb") as f:
        f.write(xml_bytes)


def _ensure_relationship(tmp_dir):
    """Ensure word/_rels/document.xml.rels includes a relationship to comments.xml."""
    rels_dir = os.path.join(tmp_dir, "word", "_rels")
    rels_path = os.path.join(rels_dir, "document.xml.rels")

    # Re-register default namespace for .rels files
    rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
    ET.register_namespace("", rel_ns)

    if not os.path.exists(rels_path):
        os.makedirs(rels_dir, exist_ok=True)
        root = ET.Element(f'{{{rel_ns}}}Relationships')
        tree = ET.ElementTree(root)
    else:
        tree = ET.parse(rels_path)
        root = tree.getroot()

    # Check if comments relationship already exists
    for rel in root:
        if rel.get("Target") == "comments.xml":
            return  # Already present

    # Find the highest existing rId number
    max_rid = 0
    for rel in root:
        rid = rel.get("Id", "")
        m = re.match(r"rId(\d+)", rid)
        if m:
            max_rid = max(max_rid, int(m.group(1)))

    new_rel = ET.SubElement(root, f'{{{rel_ns}}}Relationship')
    new_rel.set("Id", f"rId{max_rid + 1}")
    new_rel.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments")
    new_rel.set("Target", "comments.xml")

    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    xml_bytes = _fix_xml_declaration(xml_bytes)
    with open(rels_path, "wb") as f:
        f.write(xml_bytes)


def comment_docx(input_path, output_path, comments_json_path):
    """Insert Word-native comments into a .docx and save as a new file."""
    with open(comments_json_path, "r", encoding="utf-8") as f:
        comments_data = json.load(f)

    if not comments_data:
        print("No comments to insert.")
        shutil.copy2(input_path, output_path)
        return

    # Extract the docx to a temp directory
    tmp_dir = tempfile.mkdtemp(prefix="docx_review_")
    try:
        with zipfile.ZipFile(input_path, "r") as zf:
            zf.extractall(tmp_dir)

        # Parse the main document
        doc_path = os.path.join(tmp_dir, "word", "document.xml")
        # Re-register the w namespace as default for document.xml parsing
        ET.register_namespace("w", NAMESPACES["w"])
        doc_tree = ET.parse(doc_path)
        doc_root = doc_tree.getroot()

        paragraphs = _get_all_paragraphs(doc_root)
        start_id = _next_comment_id(doc_root)

        # Insert comment range markers and references into the document
        _insert_comment_refs(doc_root, paragraphs, comments_data, start_id)

        # Write updated document.xml
        xml_bytes = ET.tostring(doc_root, encoding="utf-8", xml_declaration=True)
        xml_bytes = _fix_xml_declaration(xml_bytes)
        with open(doc_path, "wb") as f:
            f.write(xml_bytes)

        # Build and write comments.xml
        comments_tree = _build_comments_xml(comments_data, start_id)
        comments_path = os.path.join(tmp_dir, "word", "comments.xml")
        comments_bytes = ET.tostring(comments_tree.getroot(), encoding="utf-8", xml_declaration=True)
        comments_bytes = _fix_xml_declaration(comments_bytes)
        with open(comments_path, "wb") as f:
            f.write(comments_bytes)

        # Update [Content_Types].xml
        _ensure_content_type(input_path, tmp_dir)

        # Update word/_rels/document.xml.rels
        _ensure_relationship(tmp_dir)

        # Repack into a new .docx
        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf_out:
            for dirpath, dirnames, filenames in os.walk(tmp_dir):
                for filename in filenames:
                    file_path = os.path.join(dirpath, filename)
                    arcname = os.path.relpath(file_path, tmp_dir)
                    zf_out.write(file_path, arcname)

        print(f"Wrote {len(comments_data)} comment(s) to {output_path}")

    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main():
    if len(sys.argv) < 3:
        print(__doc__.strip())
        sys.exit(1)

    mode = sys.argv[1]

    if mode == "read":
        path = sys.argv[2]
        if not os.path.isfile(path):
            print(f"Error: file not found: {path}", file=sys.stderr)
            sys.exit(1)
        read_docx(path)

    elif mode == "comment":
        if len(sys.argv) < 5:
            print("Usage: python docx_review.py comment <input.docx> <output.docx> <comments.json>")
            sys.exit(1)
        input_path = sys.argv[2]
        output_path = sys.argv[3]
        comments_json = sys.argv[4]
        comment_docx(input_path, output_path, comments_json)

    else:
        print(f"Unknown mode: {mode}")
        print(__doc__.strip())
        sys.exit(1)


if __name__ == "__main__":
    main()
