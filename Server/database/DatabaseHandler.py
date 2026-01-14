from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from database.DatabaseConfig import DB_BACKEND, MYSQL_CONFIG, SQLITE_PATH

if DB_BACKEND == "mysql":
    engine = create_engine(
        f"mysql+mysqlconnector://{MYSQL_CONFIG['user']}:{MYSQL_CONFIG['password']}@"
        f"{MYSQL_CONFIG['host']}/{MYSQL_CONFIG['database']}",
        echo=False, future=True
    )
else:
    engine = create_engine(f"sqlite:///{SQLITE_PATH}", echo=False, future=True)

def get_connection():
    return engine.connect()

def check_user_exists(discord_id):
    try:
        with get_connection() as conn:
            result = conn.execute(text("SELECT 1 FROM users WHERE discord_id = :discord_id"), {"discord_id": discord_id}).fetchone()
    except SQLAlchemyError:
        return 400
    return bool(result)

def create_user(discord_id, user_uid):
    try:
        with get_connection() as conn:
            conn.execute(text("INSERT INTO users (discord_id, user_uid) VALUES (:discord_id, :user_uid)"), {"discord_id": discord_id, "user_uid": user_uid})
            conn.commit()
    except SQLAlchemyError:
        return 400
    return 200

def get_user_uid(discord_id):
    try:
        with get_connection() as conn:
            result = conn.execute(text("SELECT user_uid FROM users WHERE discord_id = :discord_id"), {"discord_id": discord_id}).fetchone()
    except SQLAlchemyError:
        return 400
    return result[0] if result else False

def get_user_info(discord_id):
    try:
        with get_connection() as conn:
            result = conn.execute(text("SELECT * FROM users WHERE discord_id = :discord_id"), {"discord_id": discord_id}).fetchone()
    except SQLAlchemyError:
        return 400
    return result if result else False

def update_coin_count(discord_id, amount):
    try:
        with get_connection() as conn:
            conn.execute(text("UPDATE users SET coins = coins + :amount WHERE discord_id = :discord_id"), {"amount": amount, "discord_id": discord_id})
            conn.commit()
    except SQLAlchemyError:
        return 400
    return 200

def get_all_server_expiry_times():
    try:
        with get_connection() as conn:
            return conn.execute(text("SELECT server_id, server_last_renew_date FROM servers")).fetchall()
    except SQLAlchemyError:
        return 400

def get_all_servers_info(discord_id):
    try:
        with get_connection() as conn:
            return conn.execute(text("SELECT server_id, server_level, server_last_renew_date, cpu, ram, disk FROM servers WHERE user_uid = :user_uid"), {
                "user_uid": get_user_uid(discord_id)
            }).fetchall()
    except SQLAlchemyError:
        return 400

def get_single_server_info(server_id):
    try:
        with get_connection() as conn:
            result = conn.execute(text("SELECT server_level, server_last_renew_date, cpu, ram, disk FROM servers WHERE server_id = :server_id"), {"server_id": server_id}).fetchone()
    except SQLAlchemyError:
        return 400
    return result if result else False

def delete_server(server_id, user_id):
    try:
        with get_connection() as conn:
            conn.execute(text("UPDATE users SET used_server_slots = used_server_slots - 1 WHERE user_uid = :user_uid"), {"user_uid": get_user_uid(user_id)})
            conn.execute(text("DELETE FROM servers WHERE server_id = :server_id"), {"server_id": server_id})
            conn.commit()
    except SQLAlchemyError:
        return 400
    return 200


    