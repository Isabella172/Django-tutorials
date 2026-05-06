#django is python web framework that makes it easier to build web applications. It provides a lot of built-in features and tools that help developers to create robust and scalable web applications quickly.

#django follows an MVT (Model-View-Template) architecture, which is a variation of the traditional MVC (Model-View-Controller) architecture. In MVT,
#  the Model represents the data and business logic. it also provides data from the database and handles data manipulation. the models are usually located in the models.py file of a Django app.

#  the View handles the user interface and presentation logic, and are usually located in the views.py file of a Django app. Views receive requests from the user, process them, and return responses. They can also interact with the models to retrieve or manipulate data.

# the Template is responsible for rendering the HTML output. the templates are usually located in the templates directory of a Django app. Templates use a templating language to dynamically generate HTML based on the data provided by the views.

#urls.py file is used to define the URL patterns for the application. It maps URLs to views, allowing users to access different parts of the application through specific URLs.

#python -m venv myworld this command is used to create a virtual environment named "myworld". A virtual environment is an isolated Python environment that allows you to manage dependencies for your project without affecting the global Python installation. It helps to keep your project dependencies organized and prevents conflicts between different projects.

#myworld\Scripts\activate.bat this command is used to activate the virtual environment named "myworld" on Windows. When you activate the virtual environment, it modifies your command prompt to indicate that you are now working within that environment. This allows you to install and manage packages specific to that environment without affecting the global Python installation.

#python.exe -m pip install --upgrade pip this command is used to upgrade the pip package manager to the latest version. Pip is a tool for installing and managing Python packages, and keeping it up to date ensures that you have access to the latest features and bug fixes.

#python -m pip install Django this command is used to install the Django web framework using pip. Django is a powerful and popular web framework for building web applications in Python. By running this command, you will download and install the latest version of Django in your virtual environment, allowing you to start developing your web application using Django's features and tools.

#django-admin startproject my_tennis_club this command is used to create a new Django project named "my_tennis_club". When you run this command, it generates a directory structure for your project, including the necessary files and folders to get started with your Django application. The project will contain settings, URLs, and other configurations needed to build your web application.

#python manage.py runserver this command is used to start the development server for your Django project. When you run this command, it will launch a local web server that allows you to access your application in a web browser. By default, the server runs on http://127.0.0.1:8000/, and you can see your application in action as you develop it. The development server is intended for use during the development phase and should not be used in a production environment.

#python manage.py migrate this command is used to apply database migrations in a Django project. Migrations are a way to manage changes to the database schema over time. When you run this command, it will look for any new migrations that have been created and apply them to the database, ensuring that your database schema is up to date with your models. This is an essential step when you make changes to your models or when you set up your project for the first time.