import arxiv
import nest_asyncio
import typer

from src.models.paper import Paper
from src.models.researcher import Researcher

nest_asyncio.apply()


class SearchService:
    """Serviço responsável por buscar documentos em fontes acadêmicas confiáveis"""

    def __init__(self):
        self.max_results = 5

    def search_papers(self, query: str, max_results: int = 5) -> list[Paper]:
        """
        Busca artigos científicos na internet usando múltiplas fontes.

        Args:
            query: Termo de busca em linguagem natural
            max_results: Número máximo de resultados (padrão: 5)

        Returns:
            Lista de artigos encontrados
        """
        papers = []

        arxiv_results = self._search_arxiv(query, max_results)
        papers.extend(arxiv_results)

        return papers[:max_results]

    def _search_arxiv(self, query: str, max_results: int) -> list[Paper]:
        """Busca artigos no arXiv"""
        papers = []

        try:
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance,
            )

            for arxiv_result in search.results():
                authors = [author.name for author in arxiv_result.authors]

                paper = Paper(
                    title=arxiv_result.title,
                    authors=authors if authors else ["Autor desconhecido"],
                    abstract=arxiv_result.summary,
                    url=arxiv_result.entry_id,
                    doi=None,
                    year=(
                        arxiv_result.published.year if arxiv_result.published else None
                    ),
                    venue="arXiv",
                    citation_count=None,
                    source="arxiv",
                )
                papers.append(paper)

        except Exception as e:
            typer.echo(f"Erro ao buscar no arXiv: {e}")

        return papers

    def search_researchers(self, query: str, max_results: int = 5) -> list[Researcher]:
        """
        Busca pesquisadores na internet usando múltiplas fontes.

        Args:
            query: Termo de busca em linguagem natural (nome do pesquisador)
            max_results: Número máximo de resultados (padrão: 5)

        Returns:
            Lista de pesquisadores encontrados
        """
        researchers = []

        semanticscholar_results = self._search_semanticscholar(query, max_results)
        researchers.extend(semanticscholar_results)

        return researchers[:max_results]

    def _search_semanticscholar(self, query: str, max_results: int) -> list[Researcher]:
        """Busca pesquisadores no Semantic Scholar usando API REST"""
        researchers = []

        try:
            import requests

            base_url = "https://api.semanticscholar.org/graph/v1"

            search_endpoint = f"{base_url}/author/search"
            search_params = {
                "query": query,
                "fields": "authorId,name",
                "limit": max_results,
            }

            search_response = requests.get(
                search_endpoint, params=search_params, timeout=10
            )

            if search_response.status_code != 200:
                typer.echo(f"Erro na busca: {search_response.status_code}", err=True)
                return researchers

            authors_data = search_response.json().get("data", [])

            for author_data in authors_data:
                try:
                    author_id = author_data.get("authorId")
                    if not author_id:
                        researcher = Researcher(
                            name=author_data.get("name", query),
                            source="semanticscholar",
                        )
                        researchers.append(researcher)
                        continue

                    author_endpoint = f"{base_url}/author/{author_id}"
                    author_params = {
                        "fields": (
                            "name,affiliations,hIndex,citationCount,"
                            "paperCount,url,orcid"
                        )
                    }

                    author_response = requests.get(
                        author_endpoint, params=author_params, timeout=10
                    )

                    if author_response.status_code == 200:
                        author_details = author_response.json()

                        affiliation = None
                        if author_details.get("affiliations"):
                            aff = author_details["affiliations"][0]
                            if isinstance(aff, dict):
                                affiliation = aff.get("name")
                            else:
                                affiliation = str(aff)

                        researcher = Researcher(
                            name=author_details.get(
                                "name", author_data.get("name", query)
                            ),
                            affiliation=affiliation,
                            h_index=author_details.get("hIndex"),
                            citation_count=author_details.get("citationCount"),
                            paper_count=author_details.get("paperCount"),
                            url=(
                                author_details.get("url")
                                or f"https://www.semanticscholar.org/author/{author_id}"
                            ),
                            orcid=author_details.get("orcid"),
                            research_areas=None,
                            source="semanticscholar",
                        )
                        researchers.append(researcher)
                    else:
                        url = f"https://www.semanticscholar.org/author/{author_id}"
                        researcher = Researcher(
                            name=author_data.get("name", query),
                            url=url,
                            source="semanticscholar",
                        )
                        researchers.append(researcher)

                except Exception:
                    if isinstance(author_data, dict):
                        name = author_data.get("name", query)
                    else:
                        name = query
                    researcher = Researcher(name=name, source="semanticscholar")
                    researchers.append(researcher)

        except ImportError:
            msg = (
                "Biblioteca requests não encontrada. Instale com: pip install requests"
            )
            typer.echo(msg, err=True)
        except Exception as e:
            typer.echo(f"Erro ao buscar no Semantic Scholar: {e}")

        return researchers
