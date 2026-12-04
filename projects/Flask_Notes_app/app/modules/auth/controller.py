
from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    session,
    request
)
from urllib.parse import urlparse, urljoin

from app.modules.auth.forms import (
    RegisterForm,
    LoginForm
)

from app.modules.auth.service import AuthService
from app.common.decorators import login_required


def is_safe_url(target):

    if not target:
        return False

    host_url = urlparse(request.host_url)
    redirect_url = urlparse(urljoin(request.host_url, target))

    return (
        redirect_url.scheme in ("http", "https")
        and host_url.netloc == redirect_url.netloc
    )


class AuthController:

    @staticmethod
    def register():

        if session.get("user_id"):
            return redirect(url_for("auth.dashboard"))

        form = RegisterForm()

        if form.validate_on_submit():

            try:

                AuthService.register(
                    name=form.name.data,
                    email=form.email.data,
                    password=form.password.data
                )

                flash(
                    "Registration successful. Please login.",
                    "success"
                )

                return redirect(url_for("auth.login"))

            except ValueError as error:

                flash(str(error), "danger")

            except Exception:

                flash(
                    "Something went wrong. Please try again.",
                    "danger"
                )

        return render_template(
            "auth/register.html",
            form=form
        )

    @staticmethod
    def login():

        if session.get("user_id"):
            return redirect(url_for("auth.dashboard"))

        form = LoginForm()

        if form.validate_on_submit():

            user = AuthService.login(
                email=form.email.data,
                password=form.password.data
            )

            if user:

                # Clear old session data to prevent fixation
                session.clear()

                session["user_id"] = user.id
                session.permanent = True

                flash(
                    "Welcome back, " + user.username + "!",
                    "success"
                )

                next_url = request.args.get("next")

                if is_safe_url(next_url):
                    return redirect(next_url)

                return redirect(url_for("auth.dashboard"))

            flash(
                "Invalid email or password.",
                "danger"
            )

        return render_template(
            "auth/login.html",
            form=form
        )

    @staticmethod
    @login_required
    def dashboard():
        return redirect(url_for("notes.index"))

    @staticmethod
    @login_required
    def logout():

        session.clear()

        flash(
            "You have been logged out successfully.",
            "success"
        )

        return redirect(url_for("auth.login"))
