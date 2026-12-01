Name:		python-django-pgtrigger
Version:	4.17.0
Release:	1
Summary:	Postgres trigger support integrated with Django models.
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/AmbitionEng/django-pgtrigger
Source0:	django_pgtrigger-4.17.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(poetry-core)

%description
Postgres trigger support integrated with Django models.

%prep
%setup -q -n django_pgtrigger-4.17.0

%files
%license LICENSE
%doc README.md
%{python_sitelib}/django_pgtrigger-4.17.0.dist-info
%{python_sitelib}/pgtrigger
