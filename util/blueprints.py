import routes


def register_blueprint(app):
    app.register_blueprint(routes.auth)
    app.register_blueprint(routes.users)
    app.register_blueprint(routes.course)
    app.register_blueprint(routes.organization)
    app.register_blueprint(routes.program)
    app.register_blueprint(routes.role)
    app.register_blueprint(routes.student)
    app.register_blueprint(routes.submission)
    app.register_blueprint(routes.assessment)
    app.register_blueprint(routes.enrollment)
