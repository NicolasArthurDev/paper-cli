from typing import List, Optional
from paper.models.paper import Paper
import arxiv
import nest_asyncio
import typer

nest_asyncio.apply()


class SearchService:
    """Serviço responsável por buscar documentos em fontes acadêmicas confiáveis"""
    
    def __init__(self):
        self.max_results = 5
    
    def search_papers(self, query: str, max_results: int = 5) -> List[Paper]:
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
    
    def _search_arxiv(self, query: str, max_results: int) -> List[Paper]:
        """Busca artigos no arXiv"""
        papers = []
        
        try:
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance
            )
            
            for arxiv_result in search.results():
                authors = [author.name for author in arxiv_result.authors]
                
                paper = Paper(
                    title=arxiv_result.title,
                    authors=authors if authors else ['Autor desconhecido'],
                    abstract=arxiv_result.summary,
                    url=arxiv_result.entry_id,
                    doi=None,
                    year=arxiv_result.published.year if arxiv_result.published else None,
                    venue='arXiv',
                    citation_count=None,
                    source='arxiv'
                )
                papers.append(paper)
        
        except Exception as e:
            typer.echo(f"Erro ao buscar no arXiv: {e}")
        
        return papers
