import pytest

from cvia.domain.sources import SourcePolicy


@pytest.mark.parametrize("name", ["curriculum.pdf", "CV.PDF", "nuevo.docx", "CV.DOCX"])
def test_admits_expected_document_extensions(name: str) -> None:
    assert SourcePolicy.accepts_document_suffix(name)


@pytest.mark.parametrize(
    "name",
    ["", ".env", "cv.doc", "cv.exe", "cv.pdf.exe", "profile.zip", "cv.PdF.txt"],
)
def test_rejects_unsupported_document_extensions(name: str) -> None:
    assert not SourcePolicy.accepts_document_suffix(name)
