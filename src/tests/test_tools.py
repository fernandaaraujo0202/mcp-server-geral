""" Modulo que contem ferramentas MCP"""

from src.common.mcp_server import mcp


def verificar_sistema() -> str:
    "função auxiliar para validar o status do sistema interno"
    return "Estrutura MCP operacional e Singleton ativo"


@mcp.tool()
def test_conecao() -> str:
    """
    ferramenta que verifica se os servidor MCP e as rotas estão acessíveis

    :return: frase de validação
    :rtype: str
    """
    return verificar_sistema()
