"""OpenViking Context Database Client."""

import requests
import frappe


class OpenVikingClient:
    """Client for OpenViking context database API."""
    
    def __init__(self, base_url: str = None):
        """Initialize the OpenViking client.
        
        Args:
            base_url: OpenViking server URL (default: http://localhost:1933)
        """
        self.base_url = base_url or frappe.get_cached_value(
            "System Settings",
            None,
            "openviking_url"
        ) or "http://localhost:1933"
    
    def add_memory(self, content: str, uri: str = None, category: str = "user/memories"):
        """Store a memory/context entry.
        
        Args:
            content: The content to store
            uri: Optional URI path (auto-generated if not provided)
            category: Category for the memory
            
        Returns:
            dict: Response from OpenViking
        """
        import hashlib
        
        if not uri:
            content_hash = hashlib.md5(content.encode()).hexdigest()[:8]
            uri = f"viking://{category}/{content_hash}.md"
        
        try:
            response = requests.post(
                f"{self.base_url}/api/write",
                json={"uri": uri, "content": content},
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            frappe.log_error(
                title="OpenViking Write Error",
                message=f"Failed to write memory: {str(e)}"
            )
            return None
    
    def retrieve_context(self, query: str, max_results: int = 5):
        """Retrieve relevant context using semantic search.
        
        Args:
            query: Search query
            max_results: Maximum number of results to return
            
        Returns:
            list: Relevant context entries
        """
        try:
            response = requests.post(
                f"{self.base_url}/api/find",
                json={"query": query, "limit": max_results},
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            frappe.log_error(
                title="OpenViking Read Error",
                message=f"Failed to retrieve context: {str(e)}"
            )
            return []
    
    def is_available(self) -> bool:
        """Check if OpenViking server is running."""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
