import os
import json

# ---- VLM API keys ----
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
DASHSCOPE_API_KEY = os.environ.get("DASHSCOPE_API_KEY", "")
# OpenAI-compatible gateway (e.g. a Cloudflare AI Gateway in front of Google AI Studio): needs both key and address.
GATEWAY_API_KEY = os.environ.get("OPENAI_API_KEY", "")
GATEWAY_URL = os.environ.get("VLM_GATEWAY_URL", "")

# ---- Provider selection ----
# Explicit via VLM_PROVIDER=gateway|gemini|qwen, or auto-detected from which key is set.
# If several are set and VLM_PROVIDER is unset, the order is gateway, Gemini, Qwen.
VLM_PROVIDER = os.environ.get("VLM_PROVIDER", "").lower()
if VLM_PROVIDER not in ("gateway", "gemini", "qwen"):
    if GATEWAY_API_KEY and GATEWAY_URL:
        VLM_PROVIDER = "gateway"
    elif GEMINI_API_KEY:
        VLM_PROVIDER = "gemini"
    elif DASHSCOPE_API_KEY:
        VLM_PROVIDER = "qwen"
    else:
        VLM_PROVIDER = "gemini"  # will fail at connect time; surfaces missing-key error clearly

# Extra HTTP headers sent with every request (only the gateway needs any).
VLM_HEADERS = {}

if VLM_PROVIDER == "gateway":
    VLM_API_KEY = GATEWAY_API_KEY
    VLM_BASE_URL = GATEWAY_URL
    # The gateway attributes usage to a project and user through this header.
    VLM_HEADERS = {"cf-aig-metadata": json.dumps({
        "project_id": os.environ.get("CF_PROJECT_ID", ""),
        "user_id": os.environ.get("CF_USER_ID", ""),
    })}
    MODEL_NAME = os.environ.get("GATEWAY_MODEL", "google-ai-studio/gemini-3.8-flash")
    MODEL_NAME_LITE = os.environ.get("GATEWAY_MODEL_LITE", "google-ai-studio/gemini-3.5-flash-lite")
elif VLM_PROVIDER == "qwen":
    VLM_API_KEY = DASHSCOPE_API_KEY
    VLM_BASE_URL = "https://dashscope-us.aliyuncs.com/compatible-mode/v1"
    MODEL_NAME = os.environ.get("QWEN_MODEL", "qwen3.6-plus")
    MODEL_NAME_LITE = os.environ.get("QWEN_MODEL_LITE", "qwen3.6-flash")
else:
    VLM_API_KEY = GEMINI_API_KEY
    VLM_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
    # gemini-3.8-flash (Google's named replacement for 2.5-flash) kept returning 503 "high demand" in our tests,
    # so both roles use the lite model by default.
    MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    MODEL_NAME_LITE = os.environ.get("GEMINI_MODEL_LITE", "gemini-3.5-flash-lite")

# Target object to search for in the scene
target_object = ""
room_condition     = ""
spatial_condition  = ""
anchor_object      = ""
attribute_condition = ""
