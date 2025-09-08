"""Base Agent - 추상 클래스 템플릿"""

import asyncio
import logging
from typing import Dict, List, Any, AsyncGenerator, Optional
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Base Agent - 모든 에이전트가 상속받을 추상 클래스"""
    
    def __init__(self, agent_name: str = None, agent_description: str = None):
        self.agent_name = agent_name or "Base Agent"
        self.agent_description = agent_description or "A configurable A2A agent"
        self._initialized = False
        self.conversation_history: Dict[str, List[Dict[str, str]]] = {}
    
    @abstractmethod
    async def initialize(self):
        """에이전트 초기화 - 구현 필요"""
        pass
    
    @abstractmethod
    async def stream(self, query: str, context_id: str, task_id: str) -> AsyncGenerator[Dict[str, Any], None]:
        """사용자 요청을 처리하여 스트리밍 응답 - 구현 필요"""
        pass
    
    async def cancel(self):
        """작업 취소"""
        logger.info(f"{self.agent_name} 작업 취소")
    
    async def cleanup(self):
        """리소스 정리"""
        self._initialized = False
        logger.info(f"{self.agent_name} 정리 완료")
    
    @property
    def is_ready(self) -> bool:
        """에이전트가 준비되었는지 확인"""
        return self._initialized