from fastapi import FastAPI, Request, Form, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session

from database import get_db
from models import Categoria, Produto

app = FastAPI()
templates = Jinja2Templates(directory="templates")

from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")

# Página inicial — lista categorias e produtos
@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    categorias = db.query(Categoria).all()
    produtos = db.query(Produto).all()
    
    # Use argumentos nomeados: request, name e context
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={
            "categorias": categorias,
            "produtos": produtos
        }
    )


# Criar categoria
@app.post("/categorias")
def criar_categoria(
    nome: str = Form(...),
    descricao: str = Form(None),
    db: Session = Depends(get_db)
):
    nova = Categoria(nome=nome, descricao=descricao)
    db.add(nova)
    db.commit()
    return RedirectResponse("/", status_code=303)


# Criar produto
@app.post("/produtos")
def criar_produto(
    nome: str = Form(...),
    preco: float = Form(...),
    estoque: int = Form(...),
    categoria_id: int = Form(...),
    db: Session = Depends(get_db)
):
    novo = Produto(
        nome=nome,
        preco=preco,
        estoque=estoque,
        categoria_id=categoria_id
    )
    db.add(novo)
    db.commit()
    return RedirectResponse("/", status_code=303)