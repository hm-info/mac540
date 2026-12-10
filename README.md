# MAC540 Manual

Service guides for the MAC540 machine.

MAC540 makinesi için servis rehberleri.

## 📖 Documentation

<https://hm-info.github.io/mac540/>

- [Türkçe — Testere notch ofset matrisi](https://hm-info.github.io/mac540/saw_notch_offset_tr.html)
- [English — Saw notch offset matrix](https://hm-info.github.io/mac540/saw_notch_offset_en.html)

Each guide includes a PDF download, generated from the same Markdown during each build and not committed to the source branch.

Documentation check: `pip install -r requirements.txt` then `mkdocs build --strict`. PDF generation requires Pango, HarfBuzz Subset and DejaVu fonts; the Ubuntu packages are listed in the publishing workflow. Updates to `main` are published automatically to GitHub Pages.
