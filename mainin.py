from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SECRET_KEY'] = 'portfolio_secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'

db = SQLAlchemy(app)

# ================= MODELS =================

class Project(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    github_link = db.Column(
        db.String(300),
        nullable=False
    )

    image = db.Column(
        db.String(300),
        nullable=False
    )

    def __repr__(self):
        return self.title

# ================= ROUTES =================

@app.route('/')
def home():

    projects = Project.query.all()

    return render_template(
        'portfolio.html',
        projects=projects
    )

@app.route('/add-project', methods=['GET', 'POST'])
def add_project():

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']
        github_link = request.form['github_link']
        image = request.form['image']

        project = Project(
            title=title,
            description=description,
            github_link=github_link,
            image=image
        )

        db.session.add(project)
        db.session.commit()

        flash("Project Added")

        return redirect('/')

    return render_template('add_project.html')

@app.route('/delete-project/<int:id>')
def delete_project(id):

    project = Project.query.get_or_404(id)

    db.session.delete(project)
    db.session.commit()

    return redirect('/')

@app.route('/update-project/<int:id>', methods=['GET', 'POST'])
def update_project(id):

    project = Project.query.get_or_404(id)

    if request.method == 'POST':

        project.title = request.form['title']
        project.description = request.form['description']
        project.github_link = request.form['github_link']
        project.image = request.form['image']

        db.session.commit()

        return redirect('/')

    return render_template(
        'update_project.html',
        project=project
    )

# ================= MAIN =================

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
