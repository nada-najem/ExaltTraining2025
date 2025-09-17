from fastapi import FastAPI, HTTPException ,Depends
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, DateTime ,Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session,relationship
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime,timedelta
from dotenv import load_dotenv
from fastapi.responses import HTMLResponse
import markdown
import bleach
import hashlib
import os


#------------------------ Database Conection :- -------------------------------------------------------
database_url = "postgresql://postgres:rootroot@localhost:5432/note_database"
engine = create_engine(database_url)
SessionLocal = sessionmaker(autocommit=False , autoflush=False , bind=engine)
Base = declarative_base()

def get_db():
    database = SessionLocal()
    try:
        yield database
    finally:
        database.close()



#--------------------- Create databsse tables :- ----------------------------------------------------

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement = True)
    username = Column(String,nullable=False)
    password = Column(String,nullable=False)


class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    content = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    folder_id = Column(Integer, ForeignKey("notes_folder.id"), nullable=True)  
    deleted = Column(Boolean, default=False) 


class Folder(Base):
    __tablename__ = "notes_folder"
    id = Column(Integer ,primary_key = True ,autoincrement = True)
    name = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    notes = relationship("Note", back_populates="folder")

Note.folder = relationship("Folder", back_populates="notes")


class NoteVersion(Base):
    __tablename__ = "note_revision"
    id = Column(Integer, primary_key=True, autoincrement=True)
    note_id = Column(Integer, ForeignKey("notes.id"))
    version = Column(Integer)
    new_title = Column(String)       
    new_content = Column(String)     
    version_date = Column(DateTime, default=datetime.utcnow)


class GrammarIssue(Base):
    __tablename__ = "grammar_issues"
    id = Column(Integer, primary_key=True)
    note_id = Column(Integer, ForeignKey("notes.id"))
    issue_text = Column(String)
    suggested_fix = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

   

Base.metadata.create_all(engine)



#----------------------------- Hashing password and JWT token :- -------------------------------------------------------
password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

load_dotenv() 

secret_sign = os.getenv("SECRET_KEY", "fallback-secret")  
algorithm = "HS256"
token_expiration = 30
def hash_password(password: str):
    return password_context.hash(password)

def verify_password(plain, hashed):
    return password_context.verify(plain, hashed)

def create_access_token(user_id: int):
    expire = datetime.utcnow() + timedelta(minutes=token_expiration)
    to_encode = {"sub": str(user_id), "exp": expire}
    return jwt.encode(to_encode, secret_sign, algorithm=algorithm)

def decode_access_token(token: str):
    return jwt.decode(token, secret_sign, algorithms=[algorithm])

#---------------------------- Authentication :- -------------------------------------------------------------------

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login") 
def get_current_user(token: str = Depends(oauth2_scheme), database: Session = Depends(get_db)):
    try:
        payload = decode_access_token(token)  
        user_id = int(payload.get("sub"))    
        user = database.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    

#--------------------------- LogUp :- -------------------------------------------------------------------------------

app = FastAPI()

@app.post("/LogUp")
def logup(username: str, password: str, database: Session = Depends(get_db)):
    
    user = database.query(User).filter(User.username == username).first()
    if user:
        raise HTTPException(status_code=400, detail="Username already exists")

    
    hashed = hash_password(password)

    new_user = User(username=username, password=hashed)
    database.add(new_user)
    database.commit()
    database.refresh(new_user)

    
    token = create_access_token(new_user.id)
    return {"access_token": token, "token_type": "bearer"}


#--------------------- Refresh token :- -------------------------------------------------------------------------------
def create_refresh_token(user_id: int):
    expire = datetime.utcnow() + timedelta(days=7)  
    to_encode = {"sub": str(user_id), "exp": expire, "type": "refresh"}
    return jwt.encode(to_encode, secret_sign, algorithm=algorithm)

@app.post("/refresh")
def refresh_token(refresh_token: str, db: Session = Depends(get_db)):
    try:
        payload = decode_access_token(refresh_token)
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        user_id = int(payload.get("sub"))
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
       
        return {"access_token": create_access_token(user.id), "token_type": "bearer"}
    except Exception:
        raise HTTPException(status_code=401, detail="Refresh failed")

#------------------------ Login :- -------------------------------------------------------------------------------
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), database: Session = Depends(get_db)):
    
    user = database.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid user")


    token = create_access_token(user.id)
    refresh = create_refresh_token(user.id)
    return {"access_token": token, "refresh_token": refresh, "token_type": "bearer"}



#-------------------- Create folder endpoints :- -------------------------------------------------------------------
@app.post("/folders")
def create_folder(name: str, database: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    folder = Folder(name=name, user_id=current_user.id)
    database.add(folder)
    database.commit()
    database.refresh(folder)
    return folder

@app.patch("/notes/{note_id}/assign-folder")
def assign_folder(note_id: int, folder_id: int, database: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    note = database.query(Note).filter(Note.id == note_id, Note.user_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    folder = database.query(Folder).filter(Folder.id == folder_id, Folder.user_id == current_user.id).first()
    if not folder:
        raise HTTPException(status_code=404, detail="Folder not found")
    note.folder_id = folder.id
    database.commit()
    return {f"The note assigned to folder {folder.name}"}


#------------------ Create notes endpoints :- ----------------------------------------------------------------------
@app.post("/notes")
def create_note(title: str, content: str, folder_id: int = None, current_user: User = Depends(get_current_user), database: Session = Depends(get_db)):
    note = Note(title=title, content=content, user_id=current_user.id, folder_id=folder_id)
    database.add(note)
    database.commit()
    database.refresh(note)
    return note

#---------------- Read notes endpoint :- ---------------------------------------------------------------------------------------------

@app.get("/notes")
def get_notes(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    notes = db.query(Note).filter(Note.user_id == current_user.id, Note.deleted == False).all()
    return notes


#------------------- Update notes endpoint :- --------------------------------------------------------------------------------------

@app.put("/notes/{note_id}")
def update_note(note_id: int, new_title: str, new_content: str, current_user: User = Depends(get_current_user), database: Session = Depends(get_db)):
    note = database.query(Note).filter(Note.id == note_id, Note.user_id == current_user.id, Note.deleted == False).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

   
    next_version = database.query(NoteVersion).filter(NoteVersion.note_id == note.id).count() + 1

    version = NoteVersion(note_id=note.id,version=next_version,new_title=note.title,new_content=note.content)

    database.add(version)

    note.title = version.new_title
    note.content = version.new_content

    database.commit()
    database.refresh(note)
    return note

#----------------------------------- Soft delete note endpoint :- ----------------------------------------------------------------
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, database: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    note = database.query(Note).filter(Note.id == note_id, Note.user_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    note.deleted = True
    database.commit()
    return {"Note deleted in soft shape :)"}

#------------------------------- Grammar audit indpoint :- ------------------------------------------------------------------------

@app.post("/notes/{note_id}/audit")
def grammar_audit(note_id: int, database: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    note = database.query(Note).filter(Note.id == note_id, Note.user_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

   
    issues = []
    if "bad" in note.content:
        issues.append({"issue": "Found 'bad'", "suggestion": "Consider using 'good'"})

    
    for issue in issues:
      audit = GrammarIssue(note_id=note.id, issue_text=issue["issue"], suggested_fix=issue["suggestion"])
      database.add(audit)
    database.commit()



#---------------------------- version indpoint :- -------------------------------------------------------------------------------------------

@app.get("/notes/{note_id}/versions")
def get_note_versions(note_id: int, current_user: User = Depends(get_current_user), database: Session = Depends(get_db)):
    note = database.query(Note).filter(Note.id == note_id,Note.user_id == current_user.id,Note.deleted == False).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    
    versions = database.query(NoteVersion).filter(NoteVersion.note_id == note.id).order_by(NoteVersion.version.desc()).all()
    return versions

#--------------- Restore previous version :- ----------------------------------------------------------------------

@app.post("/notes/{note_id}/restore/{version_id}")
def restore_note_version(note_id: int, version_id: int, database: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    note = database.query(Note).filter(Note.id == note_id, Note.user_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    version = database.query(NoteVersion).filter(NoteVersion.id == version_id, NoteVersion.note_id == note_id).first()
    if not version:
        raise HTTPException(status_code=404, detail="Version not found")

  
    new_version = NoteVersion(note_id=note.id,version=database.query(NoteVersion).filter(NoteVersion.note_id == note.id).count() + 1,new_title=note.title,new_content=note.content,version_date=datetime.utcnow())

    database.add(new_version)

    note.title = version.new_title
    note.content = version.new_content
    database.commit()

    return {f"Note restored and it content : {note.content}"}

#--------------------------------  Rendered notes and ETag and accept negotiation for rendered note endpoint :- ----------------------------------------------------------------------

@app.get("/notes/{note_id}/render")
def render_note(note_id: int,current_user: User = Depends(get_current_user),database: Session = Depends(get_db),accept: str = "application/json"):
                
    note = database.query(Note).filter(Note.id == note_id,Note.user_id == current_user.id, Note.deleted == False).first()
                                
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    allowed_tags = list(bleach.sanitizer.ALLOWED_TAGS) + ["p", "pre", "span"]

    html_content = bleach.clean(markdown.markdown(note.content),tags=allowed_tags,attributes=bleach.sanitizer.ALLOWED_ATTRIBUTES)

    etag = hashlib.md5(html_content.encode()).hexdigest()

    if accept == "text/html":
        return HTMLResponse(content=html_content, headers={"ETag": etag})

    return {
        "note_id": note.id,
        "rendered_content": html_content,
        "ETag": etag
    }

