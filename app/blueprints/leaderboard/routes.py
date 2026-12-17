from . import leaderboard_bp
from flask import render_template
from flask_login import login_required
from ...models import User
from ... import models

@leaderboard_bp.route('/see_the_best')
@login_required
def see_the_best():
    top_ten = User.query.order_by(
        User.score.desc(),
        User.id.asc()
    ).limit(10).all()

    return render_template("see_the_best.html", top_ten=top_ten)
