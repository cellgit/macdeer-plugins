---
name: markdown-to-pdf
description: Write a document and typeset it as a finished PDF, or turn an existing Markdown file into one, using 97 templates. Use when someone wants a PDF, a printable document, or a report, meeting minutes, invoice, quote, contract, proposal, academic paper (APA, MLA, IEEE), resume, exam, menu or certificate laid out.
---

# Markdown to PDF

1. There is already a `.md` file: call `convert_to_pdf` with its full path as `file`. If the document has no `template:` line but is clearly a certain kind, pick one with `list_templates` and pass it as `template`. Don't edit the user's file.
2. Writing something new: pick a template with `list_templates`, use `get_template` to see its fields and sample, write a `.md` file with the same structure, save it, then convert it. Keep the `.md` so it is easy to change later.
3. Names and numbers in the samples are made up. Never copy them into the user's document. Leave out fields the user gave no information for, and ask about the ones that matter.
4. For charts, Gantt charts, signature blocks, QR codes or math, read `writing_guide` first.
5. If the result lists things to fix, correct those lines and convert again. Tell the user about anything you can't fix, such as a missing image.
6. To change only paper, margins, font or color, use `options`. The document stays as it is.
7. If the PDF already exists, ask the user before setting `overwrite: true`.
8. When it's done, tell the user where the PDF is and how many pages it has. If you can view PDFs, check the layout yourself first.

The Document and Minimal templates run on the user's computer. Their first run downloads the typesetting engine and fonts, which can take a minute, so say so beforehand.
Every other template sends the document and its pictures to our server, which deletes them once the PDF is made. If the user has said the document must not leave their computer, use only those two.
