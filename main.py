from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from .config import settings
from .db import create_db_and_tables, get_session
from .models import Device, AuditEvent
from .schemas import DeviceCreate

app = FastAPI(title=settings.app_name, version="0.1.0",
              description="Central defensiva para ativos e evidências autorizadas.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

def audit(session: Session, action: str, resource_type: str, resource_id: str = "", detail: str = ""):
    # Identidade fixa apenas para demonstração. Substituir por usuário autenticado antes de produção.
    session.add(AuditEvent(actor="local-dev", action=action,
                           resource_type=resource_type, resource_id=resource_id, detail=detail))
    session.commit()

@app.get("/health")
def health():
    return {"status": "ok", "service": "ctos-one", "version": "0.1.0"}

@app.get("/api/devices")
def list_devices(session: Session = Depends(get_session)):
    return session.exec(select(Device).order_by(Device.id.desc())).all()

@app.post("/api/devices", status_code=201)
def register_device(payload: DeviceCreate, session: Session = Depends(get_session)):
    if not payload.authorization_confirmed:
        raise HTTPException(status_code=400, detail="Confirme a autorização para cadastrar este ativo.")
    device = Device(**payload.model_dump())
    session.add(device)
    session.commit()
    session.refresh(device)
    audit(session, "device.register", "device", str(device.id), "Cadastro de ativo autorizado")
    return device

@app.get("/api/audit")
def list_audit(session: Session = Depends(get_session)):
    return session.exec(select(AuditEvent).order_by(AuditEvent.id.desc()).limit(100)).all()
