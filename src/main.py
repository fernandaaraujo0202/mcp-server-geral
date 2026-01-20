""" 
Modulo de entrada do servidor MCP que registra as ferramentas e inicia ]
"""
from src.common.mcp_server import mcp
import src.tests.test_tools

if __name__ == "__main__":
    mcp.run()
