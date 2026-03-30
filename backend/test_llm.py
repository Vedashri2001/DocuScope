from app.services.llm_service import LLMService
import traceback

try:
    LLMService.generate_response(
        query="test",
        retrieved_context="test context",
        api_key="dummy_key_to_bypass_init",
        model_name="gemini-1.5-flash"
    )
except Exception as e:
    traceback.print_exc()
