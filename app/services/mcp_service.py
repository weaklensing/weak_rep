from typing import Dict, Any, List
import httpx
from config.settings import settings


class MCPService:
    def __init__(self):
        self.servers: Dict[str, str] = {}
    
    def register_server(self, name: str, url: str):
        self.servers[name] = url
    
    async def call_tool(
        self,
        server_name: str,
        tool_name: str,
        args: Dict[str, Any]
    ) -> Dict[str, Any]:
        if server_name not in self.servers:
            return {"error": f"Server {server_name} not found"}
        
        server_url = self.servers[server_name]
        
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{server_url}/tools/{tool_name}",
                json=args
            )
            response.raise_for_status()
            return response.json()
    
    async def list_tools(self, server_name: str) -> List[str]:
        if server_name not in self.servers:
            return []
        
        server_url = self.servers[server_name]
        
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(f"{server_url}/tools")
            response.raise_for_status()
            return response.json()
    
    def list_servers(self) -> List[str]:
        return list(self.servers.keys())


mcp_service = MCPService()
