from website import create_app


if __name__ == '__main__':
    app= create_app()
    app.run(debug=True)
#this file is helful in changing the  website without manually debug starting and stopiing


