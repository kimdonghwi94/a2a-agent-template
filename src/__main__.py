"""Main entry point for A2A Agent Template"""

import json
from pathlib import Path
import asyncio

from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities, AgentCard, AgentSkill
from starlette.responses import JSONResponse, RedirectResponse

from src.executor.base_executor import BaseExecutor
from src.config import Config


def load_agent_config(config_path: str = "agent.config.json") -> dict:
    """Load agent configuration from JSON file"""
    config_file = Path(config_path)
    if config_file.exists():
        with open(config_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def create_mcp_skills_from_tools(server_name: str, tools: list[dict]) -> list[AgentSkill]:
    """Create individual AgentSkill objects for each MCP tool"""
    if not tools:
        return []
    
    skills = []
    
    for tool in tools:
        tool_name = tool.get("name", "")
        tool_desc = tool.get("description", "")
        
        if not tool_name:
            continue
        
        # Generate skill ID based on tool name
        skill_id = f"mcp_{server_name}_{tool_name}"
        
        # Generate human-readable skill name
        skill_name = tool_name.replace('_', ' ').replace('-', ' ').title()
        
        # Use tool's actual description
        description = tool_desc if tool_desc else f"{tool_name} 도구 기능"
        
        # Generate tags based on tool name and server
        tags = ["mcp", server_name, tool_name]
        
        skill = AgentSkill(
            id=skill_id,
            name=skill_name,
            description=description,
            tags=tags,
            examples=[],
        )
        
        skills.append(skill)
    
    return skills


async def create_agent_skills(tools):
    """Create agent skills from all available MCP servers"""
    if not tools:
        return []
    
    all_skills = []
    
    # 모든 MCP 서버의 도구들을 처리
    for server_name, mcp_tools in tools.items():
        if not mcp_tools:  # 도구가 없는 서버는 건너뛰기
            continue
            
        new_meta = []
        for tool in mcp_tools:
            meta_tool = {
                "name": tool.name,
                "description": tool.description,
                "inputSchema": tool.inputSchema,
                "server": server_name
            }
            new_meta.append(meta_tool)
        
        if new_meta:  # 메타데이터가 있는 경우에만 스킬 생성
            mcp_skills = create_mcp_skills_from_tools(server_name, new_meta)
            all_skills.extend(mcp_skills)
    
    return all_skills


async def create_app():
    """Create the A2A Starlette application"""
    
    # Load agent configuration
    agent_config = load_agent_config()
    
    # Get agent info from config with defaults
    agent_info = agent_config.get("agent", {})
    deployment = agent_config.get("deployment", {})
    
    # Create agent executor with configuration
    agent_executor = BaseExecutor(
        agent_name=agent_info.get("name", "Template Agent"),
        agent_description=agent_info.get("description", "A configurable A2A agent")
    )
    await agent_executor.startup()

    # Create skills from MCP tools
    all_skills = await create_agent_skills(agent_executor.agent.mcp_tools)
    
    # Add custom skills from config
    config_skills = agent_config.get("skills", [])
    for skill_config in config_skills:
        # Skip template placeholders
        if skill_config.get("id", "").startswith("{{"):
            continue
            
        skill = AgentSkill(
            id=skill_config["id"],
            name=skill_config["name"],
            description=skill_config["description"],
            tags=skill_config.get("tags", []),
            examples=skill_config.get("examples", []),
        )
        all_skills.append(skill)
    
    # Create agent card
    agent_card = AgentCard(
        name=agent_info.get("name", "Template Agent"),
        description=agent_info.get("description", "A configurable A2A protocol-based AI agent"),
        url=deployment.get("url", "http://localhost:8000/"),
        version=agent_info.get("version", "1.0.0"),
        default_input_modes=["text", "text/plain"],
        default_output_modes=["text/plain", "text/html", "text/markdown", "application/json"],
        capabilities=AgentCapabilities(
            streaming=True,
            push_notifications=False,
            state_transition_history=False,
            extensions=None
        ),
        skills=all_skills,
    )

    # Create request handler
    request_handler = DefaultRequestHandler(
        agent_executor=agent_executor,
        task_store=InMemoryTaskStore(),
    )

    # Create A2A server
    server = A2AStarletteApplication(
        agent_card=agent_card,
        http_handler=request_handler,
    )
    app = server.build()

    @app.route("/health")
    async def health(request):
        return JSONResponse({"status": "healthy", "agent": agent_executor.agent.agent_name})

    @app.route("/", methods=["GET"])
    async def root(request):
        redirect_url = deployment.get("redirect_url", "https://github.com/")
        return RedirectResponse(url=redirect_url, status_code=302)

    return app


def main():
    """Main entry point"""
    import uvicorn
    from dotenv import load_dotenv
    
    # Load environment variables
    load_dotenv()
    
    # Load configuration
    config = Config()
    
    # Create and run the app
    app = asyncio.run(create_app())
    
    uvicorn.run(
        app,
        host=config.HOST,
        port=config.PORT,
        log_level="info"
    )


if __name__ == "__main__":
    main()