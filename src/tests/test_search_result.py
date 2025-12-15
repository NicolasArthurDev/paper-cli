
from src.models import Paper, Researcher, SearchResult, SearchType


def test_search_type_enum():
    """Testa valores do enum SearchType."""
    assert SearchType.PAPER.value == "paper"
    assert SearchType.RESEARCHER.value == "researcher"


def test_paper_is_search_result():
    """Testa que Paper é uma SearchResult."""
    paper = Paper(title="Test Paper", authors=["Author"])
    assert isinstance(paper, SearchResult)


def test_researcher_is_search_result():
    """Testa que Researcher é uma SearchResult."""
    researcher = Researcher(name="Test Researcher")
    assert isinstance(researcher, SearchResult)


def test_paper_get_type():
    """Testa Paper.get_type()."""
    paper = Paper(title="Test", authors=["A"])
    assert paper.get_type() == SearchType.PAPER


def test_researcher_get_type():
    """Testa Researcher.get_type()."""
    researcher = Researcher(name="Test")
    assert researcher.get_type() == SearchType.RESEARCHER


def test_polymorphism():
    """Testa polimorfismo com SearchResult."""
    results: list[SearchResult] = [
        Paper(title="Paper 1", authors=["A"]),
        Researcher(name="Researcher 1"),
        Paper(title="Paper 2", authors=["B"], url="http://test.com"),
    ]

    types = [r.get_type() for r in results]
    assert types[0] == SearchType.PAPER
    assert types[1] == SearchType.RESEARCHER
    assert types[2] == SearchType.PAPER


def test_none_values():
    """Testa campos None."""
    paper = Paper(title="Test", authors=["A"])
    assert paper.get_url() is None
    assert paper.get_source() is None

    researcher = Researcher(name="Test")
    assert researcher.get_url() is None
    assert researcher.get_source() is None
