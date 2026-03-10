from fastapi import APIRouter
from database import SessionLocal
from models import Message, ChatSession
from schemas import ChatRequest
from huggingface_hub import InferenceClient

router = APIRouter()

client = InferenceClient(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    token="HF_TOKEN"
)


@router.post("/new_chat")
def new_chat(user_id: int):

    db = SessionLocal()

    try:
        session = ChatSession(user_id=user_id, title="New Chat")

        db.add(session)
        db.commit()
        db.refresh(session)

        return {"session_id": session.id}

    finally:
        db.close()


@router.post("/chat")
def chat(data: ChatRequest):

    db = SessionLocal()

    try:

        user_msg = Message(
            session_id=data.session_id,
            role="user",
            content=data.message
        )

        db.add(user_msg)
        db.commit()

        msgs = db.query(Message).filter(
            Message.session_id == data.session_id
        ).all()

        history = []

        for m in msgs:
            history.append({
                "role": m.role,
                "content": m.content
            })
        #sending to AI model
        response = client.chat.completions.create(
            messages=history,
            max_tokens=200
        )

        reply = response.choices[0].message.content

        bot_msg = Message(
            session_id=data.session_id,
            role="assistant",
            content=reply
        )

        db.add(bot_msg)
        db.commit()

        return {"reply": reply}

    finally:
        db.close()

@router.get("/chat_history/{session_id}")
def get_chat_history(session_id: int):

    db = SessionLocal()

    try:
        messages = db.query(Message).filter(
            Message.session_id == session_id
        ).all()

        history = []

        for msg in messages:
            history.append({
                "role": msg.role,
                "content": msg.content
            })

        return history

    finally:
        db.close()

@router.get("/summarize_chat/{session_id}")
def summarize_chat(session_id: int):

    db = SessionLocal()

    try:
        # get chat messages
        messages = db.query(Message).filter(
            Message.session_id == session_id
        ).all()

        if not messages:
            return {"summary": "No chat messages found"}

        conversation = ""

        for msg in messages:
            conversation += f"{msg.role}: {msg.content}\n"

        prompt = f"""
        Summarize the following conversation in clear bullet points:

        {conversation}
        """

        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )

        summary = response.choices[0].message.content

        return {"summary": summary}

    finally:
        db.close()