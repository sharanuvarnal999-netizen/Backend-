# core/session_store.py

sessions = {}


def get_session(session_id: str):
    """
    Get session data. If session does not exist, create a new one.
    """

    if session_id not in sessions:
        sessions[session_id] = {
            "messages": [],
            "intent": {}
        }

    return sessions[session_id]


def add_message(session_id: str, message: str):
    """
    Store user message in session history
    """

    session = get_session(session_id)
    session["messages"].append(message)


def update_intent(session_id: str, new_intent: dict):
    """
    Merge new intent data with existing session intent
    """

    session = get_session(session_id)

    for key, value in new_intent.items():
        session["intent"][key] = value


def get_intent(session_id: str):
    """
    Get stored intent for the session
    """

    session = get_session(session_id)
    return session["intent"]


def get_messages(session_id: str):
    """
    Get conversation history
    """

    session = get_session(session_id)
    return session["messages"]


def clear_session(session_id: str):
    """
    Delete a session
    """

    if session_id in sessions:
        del sessions[session_id]