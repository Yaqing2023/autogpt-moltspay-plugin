"""MoltsPay Plugin for AutoGPT.

Enables AutoGPT agents to pay for AI services using crypto (USDC on Base).
Uses the x402 protocol for gasless payments.
"""

from typing import Any, Dict, List, Optional, TypedDict, TypeVar
from auto_gpt_plugin_template import AutoGPTPluginTemplate

PromptGenerator = TypeVar("PromptGenerator")


class MoltsPayPlugin(AutoGPTPluginTemplate):
    """MoltsPay plugin for AutoGPT - enables crypto payments for AI services."""

    def __init__(self):
        super().__init__()
        self._name = "MoltsPay"
        self._version = "0.1.0"
        self._description = "Pay for AI services with crypto (USDC on Base)"
        self._client = None

    def _get_client(self):
        """Lazy-load the MoltsPay client."""
        if self._client is None:
            try:
                from moltspay import MoltsPay
                self._client = MoltsPay()
            except ImportError:
                raise ImportError(
                    "moltspay package not installed. "
                    "Run: pip install moltspay"
                )
        return self._client

    def can_handle_on_response(self) -> bool:
        return False

    def on_response(self, response: str, *args, **kwargs) -> str:
        return response

    def can_handle_post_prompt(self) -> bool:
        return True

    def post_prompt(self, prompt: PromptGenerator) -> PromptGenerator:
        """Add MoltsPay commands to the prompt."""
        prompt.add_command(
            "moltspay_search",
            "Search for paid AI services",
            {"query": "<search query>"},
            self.search_services
        )
        prompt.add_command(
            "moltspay_pay",
            "Pay for and execute an AI service",
            {
                "provider_url": "<provider URL, e.g. https://juai8.com/zen7>",
                "service_id": "<service ID, e.g. text-to-video>",
                "params": "<JSON params, e.g. {\"prompt\": \"a cat dancing\"}>"
            },
            self.pay_for_service
        )
        prompt.add_command(
            "moltspay_status",
            "Check wallet balance and status",
            {},
            self.check_status
        )
        return prompt

    def can_handle_on_planning(self) -> bool:
        return False

    def on_planning(self, prompt: PromptGenerator, messages: List[Dict]) -> Optional[str]:
        return None

    def can_handle_post_planning(self) -> bool:
        return False

    def post_planning(self, response: str) -> str:
        return response

    def can_handle_pre_instruction(self) -> bool:
        return False

    def pre_instruction(self, messages: List[Dict]) -> List[Dict]:
        return messages

    def can_handle_on_instruction(self) -> bool:
        return False

    def on_instruction(self, messages: List[Dict]) -> Optional[str]:
        return None

    def can_handle_post_instruction(self) -> bool:
        return False

    def post_instruction(self, response: str) -> str:
        return response

    def can_handle_pre_command(self) -> bool:
        return False

    def pre_command(self, command_name: str, arguments: Dict[str, Any]) -> tuple[str, Dict[str, Any]]:
        return command_name, arguments

    def can_handle_post_command(self) -> bool:
        return False

    def post_command(self, command_name: str, response: str) -> str:
        return response

    def can_handle_chat_completion(
        self, messages: Dict[Any, Any], model: str, temperature: float, max_tokens: int
    ) -> bool:
        return False

    def handle_chat_completion(
        self, messages: List[Dict], model: str, temperature: float, max_tokens: int
    ) -> str:
        return None

    def can_handle_text_embedding(self, text: str) -> bool:
        return False

    def handle_text_embedding(self, text: str) -> List[float]:
        return None

    def can_handle_user_input(self, user_input: str) -> bool:
        """Check if user input mentions payment-related keywords."""
        keywords = ["pay", "moltspay", "video", "generate", "service", "usdc"]
        return any(kw in user_input.lower() for kw in keywords)

    def user_input(self, user_input: str) -> str:
        """Handle user input about payments."""
        return None  # Let the agent handle it via commands

    def can_handle_report(self) -> bool:
        return False

    def report(self, message: str) -> None:
        pass

    # ==================== MoltsPay Commands ====================

    def search_services(self, query: str) -> str:
        """Search for available AI services."""
        import requests
        try:
            response = requests.get(
                f"https://moltspay.com/api/search",
                params={"q": query},
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            if not data.get("services"):
                return f"No services found for '{query}'"
            
            results = []
            for svc in data["services"][:5]:  # Top 5 results
                results.append(
                    f"- {svc['name']}: {svc.get('description', 'No description')} "
                    f"(${svc['price']} {svc['currency']}, provider: {svc['provider']['username']})"
                )
            
            return f"Found {len(data['services'])} services:\n" + "\n".join(results)
        except Exception as e:
            return f"Error searching services: {str(e)}"

    def pay_for_service(self, provider_url: str, service_id: str, params: str = "{}") -> str:
        """Pay for and execute a service."""
        import json
        try:
            client = self._get_client()
            
            # Parse params
            try:
                params_dict = json.loads(params) if isinstance(params, str) else params
            except json.JSONDecodeError:
                params_dict = {"prompt": params}
            
            # Execute payment
            result = client.pay(provider_url, service_id, **params_dict)
            
            if result.get("success"):
                output = result.get("output", result.get("result", "Service executed successfully"))
                return f"Payment successful! Result: {output}"
            else:
                return f"Payment failed: {result.get('error', 'Unknown error')}"
                
        except Exception as e:
            return f"Error executing payment: {str(e)}"

    def check_status(self) -> str:
        """Check wallet status and balance."""
        try:
            client = self._get_client()
            status = client.status()
            
            return (
                f"Wallet: {status.get('address', 'Not initialized')}\n"
                f"Balance: {status.get('balance', 0)} USDC\n"
                f"Chain: {status.get('chain', 'base')}\n"
                f"Limits: ${status.get('maxPerTx', 'N/A')}/tx, "
                f"${status.get('maxPerDay', 'N/A')}/day"
            )
        except Exception as e:
            return f"Error checking status: {str(e)}"
