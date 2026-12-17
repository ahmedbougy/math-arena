from . import game_bp
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ...models import UserProgress, Question
from ... import models
from ...extensions import db
import random

@game_bp.route('/play', methods=['GET', 'POST'])
@login_required
def play():
    level = current_user.level
    study_year = current_user.study_year

    all_question = Question.query.filter_by(
        level=level,
        study_year=study_year
    ).all()

    if not all_question:
        # إذا لم توجد أسئلة لهذا المستوى، ربما وصلنا لنهاية اللعبة
        flash('No questions available for this level. You have completed the game!', 'info')
        return redirect(url_for('main.dashboard'))

    solved_ids = [p.question_id for p in current_user.progress]
    unsolved_questions  = [q for q in all_question if q.id not in solved_ids]

    if not unsolved_questions :
        current_user.level += 1
        flash('Congratulations! You finished this level. Welcome to the next level!', 'success')
        db.session.commit()
        return redirect(url_for('main.dashboard'))

    question = unsolved_questions[0]
    if request.method == 'POST':
        answer = request.form.get('answer')
        if answer == question.answer :
            current_user.score += (5 * current_user.level)
            new_progress = UserProgress(user_id=current_user.id, question_id=question.id)
            db.session.add(new_progress)
            db.session.commit()
            flash('Great! Correct answer.', 'success')
        else :
            flash('Wrong! Focus more.', 'danger')

        return redirect(url_for('game.play'))

    options = [question.option1, question.option2, question.option3]
    random.shuffle(options)

    return render_template('play.html', question=question, options=options)
