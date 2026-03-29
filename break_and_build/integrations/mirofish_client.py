"""MiroFish Swarm Intelligence Client."""

import requests
import frappe


class MiroFishClient:
    """Client for MiroFish swarm intelligence API."""
    
    def __init__(self, base_url: str = None):
        """Initialize the MiroFish client.
        
        Args:
            base_url: MiroFish server URL (default: http://localhost:5001)
        """
        self.base_url = base_url or frappe.get_cached_value(
            "System Settings",
            None,
            "mirofish_url"
        ) or "http://localhost:5001"
    
    def predict(self, seed_data: str, query: str, timeout: int = 60):
        """Run a prediction using swarm intelligence.
        
        Args:
            seed_data: Context data for the swarm
            query: Prediction question or request
            
        Returns:
            dict: Prediction results from MiroFish
        """
        try:
            response = requests.post(
                f"{self.base_url}/api/predict",
                json={"seed": seed_data, "query": query},
                timeout=timeout
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            frappe.log_error(
                title="MiroFish API Error",
                message=f"Failed to call MiroFish: {str(e)}"
            )
            return None
    
    def is_available(self) -> bool:
        """Check if MiroFish server is running."""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
