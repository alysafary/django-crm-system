# Django CRM System

A comprehensive Customer Relationship Management (CRM) system built with Django.

## Features

- **Customer Management**: Track customer information, contacts, and relationships
- **Lead Management**: Manage leads with status tracking and source attribution
- **Opportunity Pipeline**: Track sales opportunities through different stages
- **Task Management**: Create and manage tasks linked to customers/opportunities
- **Notes System**: Add notes to customers and opportunities
- **Dashboard**: Overview with key metrics and recent activities
- **REST API**: Full REST API for all entities using Django REST Framework
- **User Authentication**: Secure login and registration system
- **Modern UI**: Bootstrap 5 based responsive interface

## API Endpoints

- `GET/POST /api/customers/` - List/Create customers
- `GET/PUT/DELETE /api/customers/<id>/` - Customer detail
- `GET/POST /api/leads/` - List/Create leads
- `GET/PUT/DELETE /api/leads/<id>/` - Lead detail
- `GET/POST /api/opportunities/` - List/Create opportunities
- `GET/PUT/DELETE /api/opportunities/<id>/` - Opportunity detail
- `GET/POST /api/tasks/` - List/Create tasks
- `GET/PUT/DELETE /api/tasks/<id>/` - Task detail

All API endpoints require authentication.

## Technologies Used

- Django 5.2 (LTS)
- Django REST Framework 3.15+
- Bootstrap 5
- PostgreSQL (Docker) / SQLite (local)
- Poetry (package management)
- Docker & Docker Compose

