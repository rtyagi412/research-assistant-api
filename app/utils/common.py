from urllib.parse import urlparse

def extract_arxiv_id(id_value: str) -> str:
    """
    Examples:
      'http://arxiv.org/abs/2407.15718v1'        -> '2407.15718v1'
      'http://arxiv.org/pdf/2407.15718v1.pdf'    -> '2407.15718v1'
      'http://arxiv.org/abs/cs/0701001v1'        -> 'cs/0701001v1'
    """

    if not id_value:
        raise ValueError("id_value cannot be empty")

    path = urlparse(id_value).path.lstrip("/")

    if not path:
        raise ValueError(f"bad arxiv id url: {path}")

    if path.startswith(("abs/", "pdf")):
        path = path.split("/",1)[1]

    if path.endswith(".pdf"):
        path = path[:-4]

    if not path:
        raise ValueError(f"Could not parse arXiv id from {id_value!r}")

    return path



