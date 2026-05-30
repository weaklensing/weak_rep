from fastapi import APIRouter, HTTPException
from app.models.schemas import MCPRequest
from app.services.mcp_service import mcp_service

router = APIRouter(prefix="/mcp", tags=["MCP Server"])


@router.post("/register")
async def register_server(name: str, url: str):
    try:
        mcp_service.register_server(name, url)
        return {"status": "success", "server": name}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/call")
async def call_tool(request: MCPRequest):
    try:
        return await mcp_service.call_tool(
            server_name=request.server_name,
            tool_name=request.tool_name,
            args=request.args
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/servers")
async def list_servers():
    try:
        return {"servers": mcp_service.list_servers()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/servers/{server_name}/tools")
async def list_tools(server_name: str):
    try:
        tools = await mcp_service.list_tools(server_name)
        return {"server": server_name, "tools": tools}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
