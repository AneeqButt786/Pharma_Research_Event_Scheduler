"""Pharma Research Event Scheduler - Chainlit App. Run with: chainlit run app.py"""

import chainlit as cl
from agents import Runner, set_default_openai_key
from config import get_config
from agent_defs import pharma_scheduler_agent
from utils.logging import get_logger

logger = get_logger(__name__)

def _ensure_config():
    cfg = get_config()
    set_default_openai_key(cfg["openai_api_key"])
    return cfg

@cl.on_chat_start
async def on_chat_start():
    try:
        _ensure_config()
        cl.user_session.set("chat_history", None)
        await cl.Message(content="**Pharma Research Event Scheduler** - Paste pharma research meeting text to extract event details (name, date, participants, location, description).", author="Pharma Scheduler").send()
    except ValueError as e:
        await cl.Message(content="Configuration Error: " + str(e), author="System").send()
        raise

@cl.on_message
async def on_message(message: cl.Message):
    user_content = message.content.strip()
    if not user_content:
        await cl.Message(content="Please paste pharma research meeting text.", author="Pharma Scheduler").send()
        return
    try:
        _ensure_config()
        logger.info("Processing: %s", user_content[:80])
        result = await Runner.run(pharma_scheduler_agent, user_content)
        event = result.final_output
        out = f"## Extracted Pharma Research Event\n\n**Name:** {event.name}\n**Date:** {event.date}\n**Participants:** {', '.join(event.participants)}\n**Location:** {event.location or 'N/A'}\n**Description:** {event.description or 'N/A'}"
        await cl.Message(content=out, author="Pharma Scheduler").send()
        logger.info("Response sent")
    except Exception:
        logger.exception("Query failed")
        await cl.Message(content="Something went wrong. Please try again.", author="Pharma Scheduler").send()
