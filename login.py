import flet as ft
import os
import json

# Segurança de senhas
try:
    import bcrypt
except ImportError:
    bcrypt = None  # Mostraremos aviso na UI se não estiver instalado

# Compatibilidade de cores: ft.Colors (Enum) ou colors (módulo)
try:
    COLORS = ft.Colors  # Ambientes recentes
except AttributeError:
    from flet import colors as COLORS  # Fallback para versões antigas

DATA_DIR = "storage"
USERS_FILE = os.path.join(DATA_DIR, "users.json")

def ensure_storage():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump({"users": []}, f, indent=2, ensure_ascii=False)

def load_users():
    ensure_storage()
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("users", [])
    except Exception:
        return []

def save_users(users):
    ensure_storage()
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump({"users": users}, f, indent=2, ensure_ascii=False)

def find_user(username: str, users=None):
    if users is None:
        users = load_users()
    for u in users:
        if u.get("username", "").lower() == username.lower():
            return u
    return None

def hash_password(plain: str) -> str:
    if bcrypt is None:
        return f"PLAINTEXT::{plain}"
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def check_password(plain: str, stored: str) -> bool:
    if bcrypt is None:
        return stored == f"PLAINTEXT::{plain}"
    try:
        return bcrypt.checkpw(plain.encode("utf-8"), stored.encode("utf-8"))
    except Exception:
        return False

def seed_admin(default_password: str = "admin"):
    users = load_users()
    if find_user("admin", users) is None:
        users.append({
            "username": "admin",
            "password": hash_password(default_password),
        })
        save_users(users)

def snackbar(page: ft.Page, msg: str, *, bg=COLORS.BLUE_GREY_900, color=COLORS.WHITE):
    page.snack_bar = ft.SnackBar(
        content=ft.Text(msg, color=color),
        bgcolor=bg,
        show_close_icon=True,
        behavior=ft.SnackBarBehavior.FLOATING,
    )
    page.snack_bar.open = True
    page.update()

def build_mobile_card(content: ft.Control) -> ft.Container:
    return ft.Container(
        width=390,
        padding=20,
        content=content,
        alignment=ft.alignment.center,
    )

def login_view(page: ft.Page) -> ft.Column:
    title = ft.Text("Acesso ao Sistema", size=22, weight=ft.FontWeight.BOLD)
    username = ft.TextField(label="Usuário", autofocus=True)
    password = ft.TextField(label="Senha", password=True, can_reveal_password=True)

    def do_login(_=None):
        u = (username.value or "").strip()
        p = password.value or ""
        if not u or not p:
            snackbar(page, "Informe usuario e senha.", bg=COLORS.RED_400)
            return
        user = find_user(u)
        if user and check_password(p, user.get("password", "")):
            page.session.set("user", u)
            snackbar(page, "Login realizado com sucesso!", bg=COLORS.GREEN_500)
            page.go("/home")
            page.update()
            return
        snackbar(page, "Usuário ou senha inválidos.", bg=COLORS.RED_400)

    username.on_submit = do_login
    password.on_submit = do_login

    login_btn = ft.ElevatedButton(
        "Entrar",
        on_click=do_login,
        style=ft.ButtonStyle(
            bgcolor=COLORS.BLUE_600,
            color=COLORS.WHITE,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

    register_btn = ft.TextButton(
        "Cadastre-se",
        on_click=lambda _: page.go("/cadastro"),
    )

    form = ft.Column(
        controls=[
            title,
            ft.Divider(),
            username,
            password,
            ft.Container(height=8),
            login_btn,
            ft.Container(height=4),
            ft.Row(
                controls=[
                    ft.Text("Ainda não tem conta?"),
                    register_btn,
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=12,
    )

    card = ft.Container(
        content=form,
        padding=20,
        bgcolor=COLORS.WHITE,
        border_radius=12,
        shadow=ft.BoxShadow(
            blur_radius=20,
            spread_radius=1,
            color=COLORS.BLUE_GREY_200,
        ),
    )

    root = ft.Column(
        controls=[build_mobile_card(card)],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )
    return root
def cadastro_view(page: ft.Page) -> ft.Column:
    title = ft.Text("Criar Conta", size=22, weight=ft.FontWeight.BOLD)
    user_new = ft.TextField(label="Usuário", autofocus=True)
    pass_new = ft.TextField(label="Senha", password=True, can_reveal_password=True)
    pass_conf = ft.TextField(label="Confirmar Senha", password=True, can_reveal_password=True)

    def do_register(_=None):
        u = (user_new.value or "").strip()
        p1 = pass_new.value or ""
        p2 = pass_conf.value or ""
        if not u or not p1 or not p2:
            snackbar(page, "Preencha todos os campos.", bg=COLORS.RED_400)
            return
        if p1 != p2:
            snackbar(page, "As senhas não conferem.", bg=COLORS.RED_400)
            return
        users = load_users()
        if find_user(u, users) is not None:
            snackbar(page, "Usuário já existe.", bg=COLORS.RED_400)
            return
        users.append({"username": u, "password": hash_password(p1)})
        save_users(users)
        snackbar(page, "Cadastro realizado! Faça login.", bg=COLORS.GREEN_500)
        page.go("/login")
        page.update()

    user_new.on_submit = do_register
    pass_new.on_submit = do_register
    pass_conf.on_submit = do_register

    register_btn = ft.ElevatedButton(
        "Cadastrar",
        on_click=do_register,
        style=ft.ButtonStyle(
            bgcolor=COLORS.BLUE_600,
            color=COLORS.WHITE,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

    back_btn = ft.TextButton(
        "Voltar ao login",
        on_click=lambda _: page.go("/login"),
    )

    form = ft.Column(
        controls=[
            title,
            ft.Divider(),
            user_new,
            pass_new,
            pass_conf,
            ft.Container(height=8),
            register_btn,
            ft.Container(height=4),
            ft.Row(
                controls=[back_btn],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=12,
    )

    card = ft.Container(
        content=form,
        padding=20,
        bgcolor=COLORS.GREY_50,
        border_radius=12,
        shadow=ft.BoxShadow(
            blur_radius=20,
            spread_radius=1,
            color=COLORS.BLUE_GREY_200,
        ),
    )

    root = ft.Column(
        controls=[build_mobile_card(card)],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )
    return root
def home_view(page: ft.Page) -> ft.Column:
    user = page.session.get("user") or "usuário"
    welcome = ft.Text(f"Bem-vindo, {user}!", size=22, weight=ft.FontWeight.BOLD)

    logout_btn = ft.ElevatedButton(
        "Sair",
        on_click=lambda _: (
            page.session.remove("user"),
            page.go("/login"),
            page.update()
        ),
        style=ft.ButtonStyle(
            bgcolor=COLORS.RED_500,
            color=COLORS.WHITE,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

    area = ft.Container(
        content=ft.Column(
            controls=[
                welcome,
                ft.Text("Você está autenticado. Esta é a tela inicial."),
                ft.Container(height=12),
                logout_btn,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        padding=20,
        bgcolor=COLORS.WHITE,
        border_radius=12,
        shadow=ft.BoxShadow(
            blur_radius=20,
            spread_radius=1,
            color=COLORS.BLUE_GREY_200,
        ),
    )

    root = ft.Column(
        controls=[build_mobile_card(area)],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )
    return root

def main(page: ft.Page):
    page.title = "Login - Flet"
    try:
        page.window_width = 420
        page.window_height = 860
    except Exception:
        pass

    ensure_storage()
    seed_admin()

    def route_change(_):
        page.views.clear()
        route = page.route or "/login"
        if route == "/login":
            page.bgcolor = COLORS.BLUE_GREY_50
            page.views.append(
                ft.View("/login", controls=[login_view(page)], bgcolor=page.bgcolor)
            )
        elif route == "/cadastro":
            page.bgcolor = COLORS.BLUE_GREY_100
            page.views.append(
                ft.View("/cadastro", controls=[cadastro_view(page)], bgcolor=page.bgcolor)
            )
        elif route == "/home":
            page.bgcolor = COLORS.WHITE
            page.views.append(
                ft.View("/home", controls=[home_view(page)], bgcolor=page.bgcolor)
            )
        else:
            page.go("/login")
            return
        page.update()

    def view_pop(_):
        page.views.pop()
        if page.views:
            page.go(page.views[-1].route)
        else:
            page.go("/login")

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    if bcrypt is None:
        snackbar(
            page,
            "Atenção: bcrypt não instalado. As senhas serão salvas em texto puro (apenas para testes). Execute: pip install bcrypt",
            bg=COLORS.AMBER_600,
        )

    page.go("/login")

if __name__ == "__main__":
    ft.app(target=main)
