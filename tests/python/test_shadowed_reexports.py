from io import StringIO

import pytest
from sphinx.application import Sphinx


@pytest.mark.parametrize(
    "binding",
    [
        "from .second import Entry as Entry",
        'class Entry:\n    """Final entry docstring."""',
    ],
)
def test_shadowed_reexport_does_not_warn(tmp_path, binding):
    package = tmp_path / "pkg"
    package.mkdir()
    (package / "__init__.py").write_text(
        f"from .first import Entry as Entry\n{binding}\n\n__all__ = ['Entry']\n",
        encoding="utf8",
    )
    (package / "first.py").write_text(
        'class Entry:\n    """Original entry docstring."""\n', encoding="utf8"
    )
    (package / "second.py").write_text(
        'class Entry:\n    """Final entry docstring."""\n', encoding="utf8"
    )
    (tmp_path / "conf.py").write_text(
        "extensions = ['autoapi.extension']\nautoapi_dirs = ['pkg']\n",
        encoding="utf8",
    )
    (tmp_path / "index.rst").write_text(
        "Title\n=====\n\n.. toctree::\n\n   autoapi/index\n", encoding="utf8"
    )
    warnings = StringIO()
    app = Sphinx(
        srcdir=tmp_path,
        confdir=tmp_path,
        outdir=tmp_path / "_build",
        doctreedir=tmp_path / "_doctrees",
        buildername="html",
        warning=warnings,
        warningiserror=True,
        confoverrides={
            "suppress_warnings": ["app.add_node", "app.add_directive", "app.add_role"]
        },
    )
    app.build()
    assert app.statuscode == 0, warnings.getvalue()
    html = (tmp_path / "_build" / "autoapi" / "pkg" / "index.html").read_text(
        encoding="utf8"
    )
    assert "Final entry docstring." in html
    assert "Original entry docstring." not in html
