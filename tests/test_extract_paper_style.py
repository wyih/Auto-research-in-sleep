"""Tests for tools/extract_paper_style.py prose extraction."""

import importlib.util
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "tools" / "extract_paper_style.py"


def load_module():
    spec = importlib.util.spec_from_file_location("extract_paper_style", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


eps = load_module()


def test_full_document_keeps_sentences():
    prose = eps._strip_tex(r"""
\documentclass{article}
\begin{document}
This is the first sentence. This is the second sentence.
\end{document}
""")

    assert eps._sentence_stats(prose)["count"] == 2


def test_figure_removes_caption_and_keeps_surrounding_prose():
    prose = eps._strip_tex(r"""
\begin{document}
This sentence precedes the figure.
\begin{figure}
\begin{center}Hidden figure content.\end{center}
\caption{This caption should disappear.}
Hidden text after the nested environment.
\end{figure}
This sentence follows the figure.
\end{document}
""")

    assert prose.strip() == "This sentence precedes the figure. This sentence follows the figure."
    assert eps._sentence_stats(prose)["count"] == 2


def test_nested_prose_environments_keep_text():
    prose = eps._strip_tex(r"""
\begin{document}
\begin{abstract}This abstract describes the paper.\end{abstract}
\begin{itemize}
\item This is the first item.
\begin{enumerate}
\item This is a nested item.
\end{enumerate}
\end{itemize}
\begin{theorem}This theorem preserves the claim.\end{theorem}
\end{document}
""")

    assert prose.strip() == (
        "This abstract describes the paper. This is the first item. "
        "This is a nested item. This theorem preserves the claim."
    )
    assert eps._sentence_stats(prose)["count"] == 4


def test_comments_percentages_and_standalone_tables():
    prose = eps._strip_tex(r"""
% \begin{table*}
Sales rose 5\% in June.
\begin{table*}\caption{Not prose.}\end{table*}
\begin{tabular}{ll}A & B\end{tabular}
\begin{align*}a=b.\end{align*}
Sales fell in July.
""")
    assert prose.strip() == r"Sales rose 5\% in June. Sales fell in July."


def test_cli_rebuilds_old_tex_profile_once(tmp_path, monkeypatch, capsys):
    paper = tmp_path / "paper.tex"
    paper.write_text(r"\begin{document}Sales fell. Prices rose.\end{document}")
    monkeypatch.setattr(sys, "argv", [str(MODULE_PATH), "--source", str(paper), "--out", str(tmp_path)])
    assert eps.main() == 0
    cache = Path(capsys.readouterr().out.strip())
    manifest = cache / "source_manifest.json"
    profile = cache / "style_profile.md"
    manifest.write_text(json.dumps({"tool_version": "1"}))
    profile.write_text("Sentence count: 0")
    assert eps.main() == 0
    assert "cache hit" not in capsys.readouterr().err
    assert "Sentence count: 2" in profile.read_text()
    assert json.loads(manifest.read_text())["tool_version"] == eps.TOOL_VERSION
    assert eps.main() == 0
    assert "cache hit" in capsys.readouterr().err
