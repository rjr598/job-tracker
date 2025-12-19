from __future__ import annotations
import csv 
from pathlib import Path
import typer
from rich import print
from rich.table import Table

from .repo import add_application, list_applications, add_location, update_status, add_note
from .models import Status

app = typer.Typer(help="Job Tracker (CLI + SQLite)")
app = typer.Typer(pretty_exceptions_show_locals=False)

def render_table(rows):
    table = Table(title="Applications")
    table.add_column("ID", justify="right")
    table.add_column("Company")
    table.add_column("Role")
    table.add_column("Location")
    table.add_column("Status")
    table.add_column("Applied")
    table.add_column("Follow-up")
    for r in rows:
        table.add_row(
            str(r.id),
            r.company,
            r.role,
            r.location or "-",
            r.date_applied,
            r.follow_up_date or "-",
        )
    print(table)
@app.command()
def add(
    company: str = typer.Option(..., "--company", "-c"),
    role: str = typer.Option(..., "--role", "-r"),
    date_applied: str = typer.Option(..., "--date", help="YYYY-MM-DD"),
    location: str = typer.Option(..., "--location", "-l"),
    status: Status = typer.Option("applied", "--status"),
    link: str | None = typer.Option(None, "--link"),
    follow_up: str | None = typer.Option(None, "--follow-up", help="YYYY-MM-DD"),
    notes: str | None = typer.Option(None, "--notes"),
):
    app_id = add_application(company, role, location, date_applied, status=status, link=link, follow_up_date=follow_up, notes=notes)
    print(f"[green]Added[/green] id={app_id}")

@app.command("list")
def _list(
    status: Status | None = typer.Option(None, "--status"),
    company: str | None = typer.Option(None, "--company-contains"),
    limit: int = typer.Option(50, "--limit"),
):
    rows = list_applications(status=status, company_contains=company, limit=limit)
    render_table(rows)

@app.command()
def set_location(app_id: int, location: str):
    add_location(app_id, location)
    print(f"[green]Updated location[/green] id={app_id}")

@app.command()
def set_status(app_id: int, status: Status):
    update_status(app_id, status)
    print(f"[green]Updated[/green] id={app_id} status={status}")

@app.command()
def note(app_id: int, notes:str):
    add_note(app_id, notes)
    print(f"[green]Updated[/green] id={app_id}")

@app.command()
def export_csv(path: str = "applications.csv"):
    rows = list_applications(limit=10_000)
    out = Path(path)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "company", "role", "location", "link", "status", "date_applied", "follow_up_date", "notes"])
        for r in rows:
            w.writerow([r.id, r.company, r.role, r.location, r.link or "", r.status, r.date_applied, r.follow_up_date or "", r.notes or ""])
        print(f"[green]Exported[/green] {len(rows)} rows to {out.resolve()}")
if __name__ == "__main__":
    app()