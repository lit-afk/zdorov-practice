# Схема БД
## users: id, email, hashed_password, is_active, created_at
## tasks: id, title, description, status, owner_id, created_at
## auth_sessions: id, user_id, token, expires_at