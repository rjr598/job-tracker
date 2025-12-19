from __future__ import annotations
from typing import Optional, Iterable
from .db import connect, init_db
from .models import Application, Status

def row_to_app(row) -> Application:
    return Application(
        id=row["id"],
        company=row["company"],
        role=row["role"],
        location=row["location"],
        link=row["link"],
        status=row["status"],
        date_applied=row["date_applied"],
        follow_up_date=row["follow_up_date"],
        notes=row["notes"],
    )

def add_application(
        company: str,
        role: str,
        location: str,
        date_applied: str,
        status: Status = "applied",
        link: Optional[str] = None,
        follow_up_date: Optional[str] = None,
        notes: Optional[str] = None,
) -> int:
    init_db()
    with connect() as conn:
        cur = conn.execute(
            """
            INSERT INTO applications (company, role, location, link, status, date_applied, follow_up_date, notes, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
            """,
            (company, role, location, link, status, date_applied , follow_up_date, notes),
        )
        return int(cur.lastrowid)
    
def list_applications(
    status: Optional[Status] = None,
    company_contains: Optional [str] = None,
    limit: int = 200,
) -> list[Application]:
    init_db()
    q = "SELECT * FROM applications"
    params: list[object] = []
    where: list[str] = []


    if status:
        where.append("status = ?")
        params.append(status)
    if company_contains:
        where.append("LOWER(company) LIKE ?")
        params.append(f"%{company_contains.lower()}%")
    
    if where:
        q += " WHERE " + " AND ".join(where)
    q += " ORDER BY date(date_applied) DESC, id DESC LIMIT ?"
    params.append(limit)

    with connect() as conn:
        rows = conn.execute(q, params).fetchall()
        return [row_to_app(r) for r in rows]

def add_location(app_id: int, location:str) -> None:
    init_db()
    with connect() as conn:
        cur = conn.execute(
            "UPDATE applications SET location=?, updated_at=datetime('now') WHERE id=?",
            (location, app_id),
        )
        if cur.rowcount == 0:
            raise ValueError(f"No application with id={app_id}")

def add_note(app_id: int, notes: str) -> None:
    init_db()
    with connect() as conn:
        cur = conn.execute(

            "UPDATE applications SET notes =?, updated_at=datetime('now') WHERE id=?",
            (notes, app_id),
        )
        if cur.rowcount == 0:
            raise ValueError(f"No application with id={app_id}")
    
def update_status(app_id: int, status: Status) -> None:
    init_db()
    with connect() as conn:
        cur = conn.execute(
            "UPDATE applications SET status=?, updated_at=datetime('now') WHERE id=?",
            (status, app_id),
        )
        if cur.rowcount == 0:
            raise ValueError(f"No applicaion with id={app_id}")
    