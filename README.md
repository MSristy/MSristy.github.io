# Mahmuda Akter Sristy · Research portfolio

Live site: https://msristy.github.io

The page at the root (`index.html`, `img/`) is generated. The Python source is in `source/`:

```bash
cd source
pip install pillow
python build.py          # writes dist/
python build.py --serve  # preview at http://localhost:8000
```

To update the live site, edit the content in `source/build.py`, rebuild, and copy `source/dist/*` to the repo root.
