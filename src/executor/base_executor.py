"""Base Executor - 추상 클래스 템플릿"""

import logging
from abc import ABC, abstractmethod
from typing import Dict, List, Any, AsyncGenerator

from a2a.server.agent_execution import AgentExecutor as BaseAgentExecutor, RequestContext
from a2a.server.events import EventQueue

logger = logging.getLogger(__name__)


class BaseExecutor(BaseAgentExecutor, ABC):
    """Base Executor - 모든 실행기가 상속받을 추상 클래스"""
    
    def __init__(self, agent_name: str = None, agent_description: str = None):
        self._startup_complete = False
        
    @abstractmethod
    async def startup(self):
        """에이전트 및 실행기 초기화 - 구현 필요"""
        pass
    
    @abstractmethod
    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        """사용자 요청을 처리하고 결과를 스트리밍 - 구현 필요"""
        pass
    
    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        """작업 취소"""
        pass
    
    async def cleanup(self):
        """리소스 정리"""
        pass
    
    @property
    def is_ready(self) -> bool:
        """실행기가 준비되었는지 확인"""
        return self._startup_complete