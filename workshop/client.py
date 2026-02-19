"""
Foundry IQ Client Wrapper with Deep Tracing

This wrapper exposes the internal workings of Foundry IQ's agentic retrieval
for workshop demonstration purposes.
"""

import os
import json
import time
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
from datetime import datetime

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.identity import DefaultAzureCredential
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    KnowledgeBase,
    KnowledgeBaseAzureOpenAIModel,
    KnowledgeSourceReference,
    AzureOpenAIVectorizerParameters,
    KnowledgeRetrievalOutputMode,
    KnowledgeRetrievalLowReasoningEffort,
    KnowledgeRetrievalMinimalReasoningEffort,
    KnowledgeRetrievalMediumReasoningEffort,
)
from azure.search.documents.knowledgebases import KnowledgeBaseRetrievalClient
from azure.search.documents.knowledgebases.models import (
    KnowledgeBaseMessage,
    KnowledgeBaseMessageTextContent,
    KnowledgeBaseRetrievalRequest,
    SearchIndexKnowledgeSourceParams,
)

load_dotenv()


@dataclass
class QueryTrace:
    """Captures detailed trace of a query's journey through agentic retrieval."""
    
    query: str
    timestamp: datetime = field(default_factory=datetime.now)
    
    # Stage 1: Query Planning
    original_query: str = ""
    decomposed_queries: List[str] = field(default_factory=list)
    query_planning_time_ms: float = 0
    query_planning_tokens: Dict[str, int] = field(default_factory=dict)
    
    # Stage 2: Source Selection
    available_sources: List[str] = field(default_factory=list)
    selected_sources: List[Dict[str, Any]] = field(default_factory=list)
    source_selection_reasoning: str = ""
    
    # Stage 3: Parallel Execution
    parallel_searches: List[Dict[str, Any]] = field(default_factory=list)
    search_execution_time_ms: float = 0
    
    # Stage 4: Semantic Reranking
    pre_rerank_results: List[Dict[str, Any]] = field(default_factory=list)
    post_rerank_results: List[Dict[str, Any]] = field(default_factory=list)
    rerank_time_ms: float = 0
    
    # Stage 5: Result Aggregation
    aggregated_response: str = ""
    citations: List[Dict[str, Any]] = field(default_factory=list)
    aggregation_time_ms: float = 0
    synthesis_tokens: Dict[str, int] = field(default_factory=dict)
    
    # Activity Log (raw steps)
    activity_log: List[Dict[str, Any]] = field(default_factory=list)
    
    # Iteration stats (like Pablo's demo)
    iteration_count: int = 0
    total_queries: int = 0
    
    # Totals
    total_time_ms: float = 0
    token_usage: Dict[str, int] = field(default_factory=dict)
    retrieval_effort: str = "low"
    
    # Raw data for debugging
    raw_activity: Any = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert trace to dictionary for visualization."""
        return {
            "query": self.query,
            "timestamp": self.timestamp.isoformat(),
            "stages": {
                "1_query_planning": {
                    "original": self.original_query,
                    "decomposed": self.decomposed_queries,
                    "time_ms": self.query_planning_time_ms,
                },
                "2_source_selection": {
                    "available": self.available_sources,
                    "selected": self.selected_sources,
                    "reasoning": self.source_selection_reasoning,
                },
                "3_parallel_execution": {
                    "searches": self.parallel_searches,
                    "time_ms": self.search_execution_time_ms,
                },
                "4_semantic_reranking": {
                    "before": self.pre_rerank_results,
                    "after": self.post_rerank_results,
                    "time_ms": self.rerank_time_ms,
                },
                "5_result_aggregation": {
                    "response": self.aggregated_response,
                    "citations": self.citations,
                    "time_ms": self.aggregation_time_ms,
                },
            },
            "totals": {
                "time_ms": self.total_time_ms,
                "tokens": self.token_usage,
                "effort": self.retrieval_effort,
            },
        }


class FoundryIQClient:
    """
    Wrapper around Foundry IQ SDK with deep tracing for workshop demos.
    """
    
    def __init__(
        self,
        search_endpoint: Optional[str] = None,
        search_api_key: Optional[str] = None,
        knowledge_base_name: Optional[str] = None,
        aoai_endpoint: Optional[str] = None,
        aoai_api_key: Optional[str] = None,
        aoai_deployment: Optional[str] = None,
        use_azure_ad: bool = False,
    ):
        self.search_endpoint = search_endpoint or os.getenv("AZURE_SEARCH_ENDPOINT")
        self.search_api_key = search_api_key or os.getenv("AZURE_SEARCH_API_KEY")
        self.knowledge_base_name = knowledge_base_name or os.getenv("KNOWLEDGE_BASE_NAME")
        self.aoai_endpoint = aoai_endpoint or os.getenv("AZURE_OPENAI_ENDPOINT")
        self.aoai_api_key = aoai_api_key or os.getenv("AZURE_OPENAI_API_KEY")
        self.aoai_deployment = aoai_deployment or os.getenv("AZURE_OPENAI_DEPLOYMENT")
        self.use_azure_ad = use_azure_ad or os.getenv("USE_AZURE_AD", "false").lower() == "true"
        
        # Initialize credentials
        if self.use_azure_ad:
            self.credential = DefaultAzureCredential()
        else:
            self.credential = AzureKeyCredential(self.search_api_key)
        
        # Initialize clients
        self._index_client: Optional[SearchIndexClient] = None
        self._kb_client: Optional[KnowledgeBaseRetrievalClient] = None
        
        # Trace history for workshop replay
        self.trace_history: List[QueryTrace] = []
    
    @property
    def index_client(self) -> SearchIndexClient:
        if self._index_client is None:
            self._index_client = SearchIndexClient(
                endpoint=self.search_endpoint,
                credential=self.credential
            )
        return self._index_client
    
    @property
    def kb_client(self) -> KnowledgeBaseRetrievalClient:
        if self._kb_client is None:
            self._kb_client = KnowledgeBaseRetrievalClient(
                endpoint=self.search_endpoint,
                knowledge_base_name=self.knowledge_base_name,
                credential=self.credential
            )
        return self._kb_client
    
    def create_knowledge_base(
        self,
        name: str,
        description: str,
        knowledge_sources: List[str],
        retrieval_instructions: Optional[str] = None,
        answer_instructions: Optional[str] = None,
        retrieval_effort: str = "low",
    ) -> KnowledgeBase:
        """
        Create or update a knowledge base with the specified configuration.
        """
        # Map effort level to SDK models
        effort_map = {
            "minimal": KnowledgeRetrievalMinimalReasoningEffort,
            "low": KnowledgeRetrievalLowReasoningEffort,
            "medium": KnowledgeRetrievalMediumReasoningEffort,
        }
        
        aoai_params = AzureOpenAIVectorizerParameters(
            resource_url=self.aoai_endpoint,
            api_key=self.aoai_api_key,
            deployment_name=self.aoai_deployment,
            model_name=self.aoai_deployment,
        )
        
        kb = KnowledgeBase(
            name=name,
            description=description,
            retrieval_instructions=retrieval_instructions,
            answer_instructions=answer_instructions or "Provide concise answers with citations.",
            output_mode=KnowledgeRetrievalOutputMode.ANSWER_SYNTHESIS,
            knowledge_sources=[KnowledgeSourceReference(name=ks) for ks in knowledge_sources],
            models=[KnowledgeBaseAzureOpenAIModel(azure_open_ai_parameters=aoai_params)],
            retrieval_reasoning_effort=effort_map.get(retrieval_effort, KnowledgeRetrievalLowReasoningEffort),
        )
        
        self.index_client.create_or_update_knowledge_base(kb)
        return kb
    
    def retrieve_with_trace(
        self,
        query: str,
        knowledge_source_names: Optional[List[str]] = None,
        system_message: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        include_activity: bool = True,
        retrieval_effort: str = "low",
        output_mode: str = "answer_synthesis",
    ) -> QueryTrace:
        """
        Execute retrieval and capture detailed trace for visualization.
        
        This is the core method for the "Query Autopsy" workshop module.
        Uses official SDK patterns from Microsoft samples.
        
        Args:
            query: The user's question
            knowledge_source_names: Optional list of specific knowledge sources to query
            system_message: Optional system instructions
            conversation_history: Optional list of prior messages [{"role": "user/assistant", "content": "..."}]
            include_activity: Whether to capture pipeline activity trace
            retrieval_effort: "minimal", "low", or "medium" reasoning effort
            output_mode: "answer_synthesis" or "extractive_data"
        """
        # Map effort level to SDK constants
        effort_map = {
            "minimal": KnowledgeRetrievalMinimalReasoningEffort,
            "low": KnowledgeRetrievalLowReasoningEffort,
            "medium": KnowledgeRetrievalMediumReasoningEffort,
        }
        reasoning_effort = effort_map.get(retrieval_effort, KnowledgeRetrievalLowReasoningEffort)
        
        # Map output mode to SDK constants
        output_mode_value = (
            KnowledgeRetrievalOutputMode.EXTRACTIVE_DATA 
            if output_mode == "extractive_data" 
            else KnowledgeRetrievalOutputMode.ANSWER_SYNTHESIS
        )
        
        trace = QueryTrace(query=query, original_query=query, retrieval_effort=retrieval_effort)
        start_time = time.perf_counter()
        
        # Build messages following the official SDK pattern
        messages = []
        
        # Add conversation history if provided (official pattern excludes system messages from retrieval)
        if conversation_history:
            for msg in conversation_history:
                if msg.get("role") != "system":  # Skip system messages per SDK sample
                    messages.append(
                        KnowledgeBaseMessage(
                            role=msg["role"],
                            content=[KnowledgeBaseMessageTextContent(text=msg["content"])]
                        )
                    )
        
        # Add the current user query
        messages.append(
            KnowledgeBaseMessage(
                role="user",
                content=[KnowledgeBaseMessageTextContent(text=query)]
            )
        )
        
        # Build knowledge source params with all recommended flags (per official sample)
        # If no specific sources provided, get all sources from the knowledge base
        ks_params = []
        sources_to_use = knowledge_source_names
        
        if not sources_to_use:
            # Try to get all knowledge sources from the KB
            try:
                kb = self._index_client.get_knowledge_base(self.knowledge_base_name)
                if kb and kb.knowledge_sources:
                    sources_to_use = [ks.name for ks in kb.knowledge_sources]
            except Exception:
                pass  # Fall back to no sources specified
        
        if sources_to_use:
            for ks_name in sources_to_use:
                ks_params.append(
                    SearchIndexKnowledgeSourceParams(
                        knowledge_source_name=ks_name,
                        include_references=True,
                        include_reference_source_data=True,
                        always_query_source=True,  # Per official sample
                    )
                )
        
        # Build request per official SDK pattern
        request = KnowledgeBaseRetrievalRequest(
            messages=messages,
            knowledge_source_params=ks_params if ks_params else None,
            include_activity=include_activity,
            retrieval_reasoning_effort=reasoning_effort,
            output_mode=output_mode_value,
        )
        
        # Execute retrieval
        stage_start = time.perf_counter()
        result = self.kb_client.retrieve(retrieval_request=request)
        
        # Parse the result and populate trace
        self._populate_trace_from_result(trace, result, stage_start)
        
        # Calculate total time
        trace.total_time_ms = (time.perf_counter() - start_time) * 1000
        
        # Store in history
        self.trace_history.append(trace)
        
        return trace
    
    def _populate_trace_from_result(self, trace: QueryTrace, result: Any, start_time: float):
        """
        Parse the retrieval result and populate trace stages.
        Uses .as_dict() pattern from official samples for serialization.
        """
        # Track extractive data content for later use
        extractive_content_map = {}
        
        # Extract response text (official pattern: result.response -> resp.content -> content.text)
        if result.response:
            response_parts = []
            for resp in result.response:
                if resp.content:
                    for content in resp.content:
                        if hasattr(content, 'text') and content.text:
                            response_parts.append(content.text)
            trace.aggregated_response = "\n\n".join(response_parts) if response_parts else ""
            
            # Check if response is extractive data JSON (starts with [ and contains ref_id)
            if trace.aggregated_response.strip().startswith('['):
                try:
                    extractive_data = json.loads(trace.aggregated_response)
                    if isinstance(extractive_data, list):
                        for item in extractive_data:
                            if isinstance(item, dict) and 'ref_id' in item:
                                ref_id = str(item.get('ref_id', ''))
                                extractive_content_map[ref_id] = item.get('content', '')
                except (json.JSONDecodeError, TypeError):
                    pass  # Not valid JSON, treat as normal response text
        
        # Extract activity data using .as_dict() pattern from official sample
        if hasattr(result, 'activity') and result.activity:
            activity = result.activity
            trace.raw_activity = activity
            
            # Convert to list for iteration
            activity_items = list(activity) if hasattr(activity, '__iter__') else []
            
            for item in activity_items:
                # Use as_dict() if available (official SDK pattern)
                if hasattr(item, 'as_dict'):
                    item_dict = item.as_dict()
                else:
                    item_dict = {}
                
                item_type = type(item).__name__
                log_entry = {'type': item_type}
                
                # Extract timing
                elapsed_ms = getattr(item, 'elapsed_ms', 0)
                if elapsed_ms:
                    log_entry['elapsed_ms'] = elapsed_ms
                
                # Handle Query Planning
                if 'QueryPlanning' in item_type:
                    trace.query_planning_tokens = {
                        'input': getattr(item, 'input_tokens', 0),
                        'output': getattr(item, 'output_tokens', 0),
                    }
                    trace.query_planning_time_ms = elapsed_ms
                    log_entry['input_tokens'] = trace.query_planning_tokens['input']
                    log_entry['output_tokens'] = trace.query_planning_tokens['output']
                
                # Handle Azure Blob Search Activities
                if 'AzureBlob' in item_type:
                    ks_name = getattr(item, 'knowledge_source_name', 'unknown')
                    result_count = getattr(item, 'count', 0)
                    
                    # Get search query from azure_blob_arguments
                    search_query = ''
                    args = getattr(item, 'azure_blob_arguments', None)
                    if args:
                        if isinstance(args, dict):
                            search_query = args.get('search', '')
                        elif hasattr(args, 'search'):
                            search_query = args.search or ''
                    
                    search_entry = {
                        'source': ks_name,
                        'query': search_query,
                        'results_count': result_count,
                        'duration_ms': elapsed_ms,
                    }
                    trace.parallel_searches.append(search_entry)
                    
                    # Track sources
                    if ks_name and ks_name not in [s.get('name') for s in trace.selected_sources]:
                        trace.selected_sources.append({'name': ks_name, 'selected': True})
                    
                    log_entry['knowledge_source_name'] = ks_name
                    log_entry['search_query'] = search_query
                    log_entry['count'] = result_count
                
                # Handle Agentic Reasoning
                if 'AgenticReasoning' in item_type:
                    reasoning_tokens = getattr(item, 'reasoning_tokens', 0)
                    log_entry['reasoning_tokens'] = reasoning_tokens
                    
                    # Get effort level
                    effort = getattr(item, 'retrieval_reasoning_effort', None)
                    if effort:
                        if hasattr(effort, 'kind'):
                            log_entry['effort'] = effort.kind
                        elif isinstance(effort, dict):
                            log_entry['effort'] = effort.get('kind', '')
                
                # Handle Answer Synthesis
                if 'AnswerSynthesis' in item_type:
                    trace.synthesis_tokens = {
                        'input': getattr(item, 'input_tokens', 0),
                        'output': getattr(item, 'output_tokens', 0),
                    }
                    trace.aggregation_time_ms = elapsed_ms
                    log_entry['input_tokens'] = trace.synthesis_tokens['input']
                    log_entry['output_tokens'] = trace.synthesis_tokens['output']
                
                trace.activity_log.append(log_entry)
            
            # Calculate iteration stats (like Pablo's demo: "2 iterations, 15 queries")
            trace.iteration_count = sum(1 for entry in trace.activity_log if 'QueryPlanning' in entry.get('type', ''))
            trace.total_queries = len(trace.parallel_searches)
        
        # Extract citations from references
        if hasattr(result, 'references') and result.references:
            for ref in result.references:
                # Convert ref to dict for inspection
                ref_dict = ref.as_dict() if hasattr(ref, 'as_dict') else {}
                
                # Get source_data dict (may be empty in answer_synthesis mode)
                source_data = getattr(ref, 'source_data', None) or {}
                if hasattr(source_data, 'as_dict'):
                    source_data = source_data.as_dict()
                elif not isinstance(source_data, dict):
                    source_data = {}
                
                # Get blob URL from ref_dict (preferred) or source_data fallback
                blob_url = (
                    ref_dict.get('blob_url', '') or
                    source_data.get('blob_url', '') or 
                    source_data.get('url', '') or
                    source_data.get('source_url', '') or
                    getattr(ref, 'blob_url', '') or 
                    getattr(ref, 'url', '') or
                    ''
                )
                title = ''
                if blob_url:
                    # Extract filename from URL
                    title = blob_url.split('/')[-1] if '/' in blob_url else blob_url
                
                # Extract chunk content from source_data (check all common keys)
                chunk_content = (
                    source_data.get('snippet', '') or
                    source_data.get('content', '') or
                    source_data.get('text', '') or
                    source_data.get('chunk', '') or
                    source_data.get('document_content', '') or
                    source_data.get('data', '') or
                    getattr(ref, 'content', None) or 
                    getattr(ref, 'chunk', None) or 
                    getattr(ref, 'text', None) or
                    getattr(ref, 'snippet', None) or
                    ''
                )
                
                # If chunk is a complex object, try to get text from it
                if chunk_content and hasattr(chunk_content, 'text'):
                    chunk_content = chunk_content.text
                elif chunk_content and hasattr(chunk_content, 'content'):
                    chunk_content = chunk_content.content
                elif chunk_content and isinstance(chunk_content, dict):
                    chunk_content = chunk_content.get('text', '') or chunk_content.get('content', '') or chunk_content.get('snippet', '') or str(chunk_content)
                
                # Fallback: if no chunk extracted, show raw source_data keys for debugging
                if not chunk_content and source_data:
                    chunk_content = json.dumps(source_data, indent=2, default=str)
                
                citation = {
                    'id': getattr(ref, 'id', ''),
                    'source': getattr(ref, 'knowledge_source_name', '') or 'Knowledge Base',
                    'title': title or f"Reference {getattr(ref, 'id', '')}",
                    'url': blob_url,
                    'chunk': str(chunk_content) if chunk_content else '',
                    'score': getattr(ref, 'reranker_score', None),
                    'activity_source': getattr(ref, 'activity_source', None),
                }
                
                # Add extractive content if available (from extractive_data output mode)
                ref_id = str(getattr(ref, 'id', ''))
                if ref_id in extractive_content_map:
                    citation['chunk'] = extractive_content_map[ref_id]
                
                trace.citations.append(citation)
            
            # Use citations for rerank results (include source for L2/L3 display)
            if not trace.post_rerank_results and trace.citations:
                trace.post_rerank_results = [
                    {'title': c['title'], 'score': c.get('score', 0), 'source': c.get('source', '')}
                    for c in trace.citations
                ]
        
        # Calculate search execution time from parallel searches
        if trace.parallel_searches:
            trace.search_execution_time_ms = sum(s.get('duration_ms', 0) for s in trace.parallel_searches)
        
        # Record total elapsed time (this is the only timing we can actually measure)
        end_time = time.perf_counter()
        trace.total_time_ms = (end_time - start_time) * 1000
    
    def list_knowledge_bases(self) -> List[str]:
        """List all knowledge bases on the search service."""
        kbs = self.index_client.list_knowledge_bases()
        return [kb.name for kb in kbs]
    
    def get_knowledge_base(self, name: str) -> Optional[KnowledgeBase]:
        """Get a specific knowledge base by name."""
        try:
            return self.index_client.get_knowledge_base(name)
        except Exception:
            return None
    
    def delete_knowledge_base(self, name: str) -> bool:
        """Delete a knowledge base."""
        try:
            self.index_client.delete_knowledge_base(name)
            return True
        except Exception:
            return False


def create_demo_client() -> FoundryIQClient:
    """Factory function to create a configured client for workshop demos."""
    return FoundryIQClient()
