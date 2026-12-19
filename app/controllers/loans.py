
"""CONTROLLER for borrowing, returning, and filtering loans."""

from datetime import date

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.services import LibraryError, get_library_service

bp = Blueprint("loans", __name__, url_prefix="/loans")


@bp.route("/")
def list_loans():
    service = get_library_service()

    show = request.args.get("show", "all")
    today = date.today()

    all_loans = service.loans.get_all()

    active_loans = [
        loan for loan in all_loans
        if not loan.is_returned
    ]

    completed_loans = [
        loan for loan in all_loans
        if loan.is_returned
    ]

    filters = {
        "all": all_loans,

        "not_yet_due": [
            loan for loan in active_loans
            if (loan.due_date - today).days > 3
        ],

        "due_soon": [
            loan for loan in active_loans
            if 1 <= (loan.due_date - today).days <= 3
        ],

        "due_today": [
            loan for loan in active_loans
            if (loan.due_date - today).days == 0
        ],

        "overdue": [
            loan for loan in active_loans
            if loan.due_date < today
        ],

        "completed": completed_loans,
    }

    if show not in filters:
        show = "all"

    loans = filters[show]

    counts = {
        "all": len(all_loans),
        "not_yet_due": len(filters["not_yet_due"]),
        "due_soon": len(filters["due_soon"]),
        "due_today": len(filters["due_today"]),
        "overdue": len(filters["overdue"]),
        "completed": len(filters["completed"]),
    }

    return render_template(
        "loans/list.html",
        loans=loans,
        show=show,
        counts=counts,
        today=today
    )


@bp.route("/borrow", methods=["GET", "POST"])
def borrow():
    service = get_library_service()

    if request.method == "POST":
        try:
            service.borrow_book(
                int(request.form["book_id"]),
                int(request.form["member_id"])
            )
            flash("Book borrowed successfully.", "success")
            return redirect(url_for("loans.list_loans"))

        except LibraryError as e:
            flash(str(e), "error")

    available_books = [
        book for book in service.books.get_all()
        if book.available_copies > 0
    ]

    return render_template(
        "loans/borrow.html",
        books=available_books,
        members=service.members.get_all(),
        loan_days=service.loan_days,
        selected_book=request.args.get("book_id", type=int),
    )


@bp.route("/<int:loan_id>/return", methods=["POST"])
def return_book(loan_id):
    service = get_library_service()

    try:
        loan = service.return_book(loan_id)
        flash(f'"{loan.book_title}" was returned.', "success")

    except LibraryError as e:
        flash(str(e), "error")

    return redirect(url_for("loans.list_loans"))
