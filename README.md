# CT - Framework Web

## Membres du Groupe

- **Maximilien Goujon** <maximilien.goujon@etu.univ-orleans.fr>
- **Nathan Nicolessi** <nathan.nicolessi@etu.univ-orleans.fr>
- **Lisa Blavot** <lisa.blavot@etu.univ-orleans.fr>
- **Theo Cretel** <theo.cretel@etu.univ-orleans.fr>

## Configuration Docker

- `USERNAME=$(id -un) USERID=$(id -u) docker-compose up -d`
- `docker exec -ti fw1-ct-"changeme" whoami`

# Question 1

- `django-admin startproject ct`
- `cd ct`
- `python manage.py startapp uo`
- `python manage.py runserver 0.0.0.0:8000 &`
- **Ajout de `"uo.apps.UoConfig",` dans le fichier `ct/settings.py`**
- **Création d'un fichier `.gitignore`**

# Question 2

- **Creation d'un templates about.html**
- **Ajout de**
  - `path("", include("uo.urls")),` _dans `ct/urls.py`_
  - `path("about/", views.about, name="about"),` _dans `uo/urls.py`_

# Question 3

- `python manage.py createsuperuser` : _Crée un super utilisateur._
  - **username :** `ct`
  - **email :** `ct@framework.web`
  - **password :** `Framework1234`

# Question 4

- `mkdir -p uo/fixtures` _(création du dossier fixtures)_
- `touch uo/fixtures/enseignant.json` _(création du fichier enseignants.json)_
- **Ajout des professeur dans la page admin**
- `python manage.py dumpdata auth.User --indent 5 > ct/uo/fixtures/enseignant.json` _(création des fixtures)_
- `python manage.py loaddata enseignant` _(commande pour l'ajout des fixtures)_
- **Les mots de passe sont de cette forme `"Nom"1234`** _(ex: `Couvreur1234`, `Loulergue1234`)_

# Question 5

- **Création d'un model `Formation` dans le fichier `uo/models.py`**
- **Ajout d'une relation OneToOne dans le model `Formation`**
- `python manage.py makemigrations`
- `python manage.py migrate`
- **Ajout de `admin.site.register(Formation)` dans `uo/admin.py`**

# Question 6

- `touch uo/fixtures/formation.json` _(création du fichier formation.json)_
- `python manage.py loaddata formation` _(commande pour l'ajout des fixtures)_

# Question 7

- **Création d'un model `UE` dans le fichier `uo/models.py`**
- **Ajout de 2 relations ManyToMany dans le model `UE`**
- `python manage.py makemigrations`
- `python manage.py migrate`
- **Ajout de `admin.site.register(UE)` dans `uo/admin.py`**

# Question 8

- `touch uo/fixtures/ue.json` _(création du fichier ue.json)_
- `python manage.py loaddata enseignant` _(commande pour l'ajout des fixtures)_

# Question 9

- **Création d'une vue pour les formations** _`uo/views.py`_
- **Création d'un template pour voir les formations** _`templates/uo/formation.html`_
- **Ajout de** `path("formation/<int:formation_id>", views.formation, name="formation"),` **dans** _`uo/urls.py`_

# Question 10

- **Création d'une vue pour les UEs** _`uo/views.py`_
- **Création d'un template pour voir les UEs** _`templates/uo/ue.html`_
- **Ajout de** `path("ue/<int:ue_id>", views.ue, name="ue"),` **dans** _`uo/urls.py`_

# Question 11

- **Création d'une vue pour la liste des formations** _`uo/views.py`_
- **Création d'un template pour voir la liste des formations** _`templates/uo/all_formation.html`_
- **Ajout de** `path("all_formation/<int:formation_id>", views.all_formation, name="all_formation"),` **dans** _`uo/urls.py`_

# Question 12

- **Création d'une vue pour la liste des UE** _`uo/views.py`_
- **Création d'un template pour voir la liste des UE** _`templates/uo/all_ue.html`_
- **Ajout de** `path("all_ue/<int:ue_id>", views.all_ue, name="all_ue"),` **dans** _`uo/urls.py`_

# Question 13

- **Création d'un formulaire pour ajouter une formation** _`uo/forms.py`_
- **Création d'une vue pour ajouter une UE** _`uo/views.py`_
- **Création d'un template pour voir ajouter une UE** _`templates/uo/new_ue.html`_
- **Ajout de** `path("ue/ajouter", views.new_ue, name="new_ue"),` **dans** _`uo/urls.py`_

# Question 14

- **Création d'un template menu pour faire une navbar** _`templates/uo/menu.html`_
- **Ajout de** `path("", views.index, name="index"),` **dans** _`uo/urls.py`_
- **Création d'un template page principale** _`templates/uo/index.html`_
- **Création d'une vue pour la page principale** _`uo/views.py`_
- **Ajout de** `path("", views.index, name="index"),` **dans** _`uo/urls.py`_

# Question 15

- **Création d'une vue pour modifier une UE** _`uo/views.py`_
- **Création d'un template pour modifier une UE** _`templates/uo/edit_ue.html`_
- **Ajout de** `path("ue/modifier/<int:ue_id>", views.edit_ue, name="edit_ue"),` **dans** _`uo/urls.py`_

# Question 16

- **Création d'une vue pour supprimer une UE** _`uo/views.py`_
- **Création d'un template pour modifier une UE** _`templates/uo/delete_ue.html`_
- **Ajout de** `path("ue/supprimer/<int:ue_id>", views.delete_ue, name="delete_ue"),` **dans** _`uo/urls.py`_

# Question 17

- **Intégration de Bootstrap `'django_bootstrap5',` dans le fichier `settings.py`**
- **Modification des templates pour bootstrap** _`templates/uo/*.html`_

# Question 18

- **Ajout d'un url pour le login `path("accounts/", include("django.contrib.auth.urls")),`** _`ct/urls.py`_
- **Ajout de `LOGOUT_REDIRECT_URL = 'index'` dans `ct/settings.py`**
- **Création d'un template pour le login** _`templates/registration/login.html`_
- **Modification de la navbar (template principal) pour ajouter le bouton login/logout** _`templates/uo/menu.html`_

# Question 19

- **Ajout de `from django.contrib.auth.decorators import login_required` dans `uo/views.py`**
- **Ajout du décorateur pour les fonctions nécessitant d'être authetifié `@login_required`**
- **Ajout de `request.user` dans les fonctions nécessitant l'utilisateur connecté**
- **Modification des templates pour faire en sorte que seul l'utilisateur qui à créé la collection puisse voir les détails et autres modification**

# Question 20

- **Création d'une vue pour l'affichage des détails d'une formation** _`uo/views.py`_
- **Création d'un template pour afficher les détails d'une formation** _`templates/uo/details.html`_
- **Ajout de** `path("formation/<int:formation_id>/details", views.details, name="details"),` **dans** _`uo/urls.py`_
- **Modification du template `formation` pour ajouter un lien vers `details` lorsque le responsable en question va sur la page de la formation** _`templates/uo/formation.html`_
