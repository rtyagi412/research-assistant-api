import pytest
from app.utils.common import extract_arxiv_id


def test_extract_arxiv_id_abs():
    assert extract_arxiv_id("http://arxiv.org/abs/2407.15718v1") == "2407.15718v1"


def test_extract_arxiv_id_pdf():
    assert extract_arxiv_id("http://arxiv.org/pdf/2407.15718v1.pdf") == "2407.15718v1"


def test_extract_arxiv_id_category():
    assert extract_arxiv_id("http://arxiv.org/abs/cs/0701001v1") == "cs/0701001v1"


def test_extract_arxiv_id_empty():
    with pytest.raises(ValueError):
        extract_arxiv_id("")


def test_extract_arxiv_id_bad_url():
    with pytest.raises(ValueError):
        extract_arxiv_id("http://arxiv.org/abs/")