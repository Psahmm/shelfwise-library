
"""
SERVICE LAYER: the library's business rules.

The service RECEIVES its repositories through the constructor
(dependency injection). It works with ANY object that follows the
repository contract, so it never knows whether it is talking to
PostgreSQL or to the in-memory repositories used in the tests.
"""

from datetime import date, timedelta
from collections import Counter


class LibraryError(Exception):
    """A business rule was broken (shown to the user as a flash message)."""


class LibraryService:
    def __init__(self, book_repo, member_repo, loan_repo, loan_days=14, max_active_loans=3):
        self.books = book_repo
        self.members = member_repo
        self.loans = loan_repo
        self.loan_days = loan_days
        self.max_active_loans = max_active_loans

    # ---------- Borrowing ----------
    def borrow_book(self, book_id: int, member_id: int, today: date = None):
        from app.models import Loan

        today = today or date.today()
        book = self.books.get_by_id(book_id)
        member = self.members.get_by_id(member_id)

        if book is None:
            raise LibraryError("Book not found.")
        if member is None:
            raise LibraryError("Member not found.")
        if book.available_copies < 1:
            raise LibraryError(f'No copies of "{book.title}" are available right now.')
        if self.loans.count_active_for_member(member_id) >= self.max_active_loans:
            raise LibraryError(
                f"{member.full_name} already has {self.max_active_loans} borrowed books "
                f"(the maximum). Return a book first."
            )

        loan = Loan(
            book_id=book.id,
            member_id=member.id,
            borrow_date=today,
            due_date=today + timedelta(days=self.loan_days)
        )
        self.loans.add(loan)

        book.available_copies -= 1
        self.books.update(book)
        return loan

    def return_book(self, loan_id: int, today: date = None):
        today = today or date.today()
        loan = self.loans.get_by_id(loan_id)

        if loan is None:
            raise LibraryError("Loan record not found.")
        if loan.return_date is not None:
            raise LibraryError("This book has already been returned.")

        loan.return_date = today
        self.loans.update(loan)

        book = self.books.get_by_id(loan.book_id)
        if book is not None:
            book.available_copies = min(
                book.available_copies + 1,
                book.total_copies
            )
            self.books.update(book)

        return loan

    # ---------- Safe deletes ----------
    def delete_book(self, book_id: int):
        if self.loans.count_active_for_book(book_id) > 0:
            raise LibraryError("This book is currently borrowed and cannot be deleted.")
        self.books.delete(book_id)

    def delete_member(self, member_id: int):
        if self.loans.count_active_for_member(member_id) > 0:
            raise LibraryError("This member still has borrowed books and cannot be deleted.")
        self.members.delete(member_id)

    # ---------- Book copies ----------
    def save_book(self, book, is_new: bool):
        """Keep available_copies consistent when total_copies changes."""

        if book.total_copies < 1:
            raise LibraryError("Total copies must be at least 1.")

        if is_new:
            book.available_copies = book.total_copies
            return self.books.add(book)

        borrowed = self.loans.count_active_for_book(book.id)

        if book.total_copies < borrowed:
            raise LibraryError(
                f"{borrowed} copies are currently borrowed; total copies cannot be lower than that."
            )

        book.available_copies = book.total_copies - borrowed
        return self.books.update(book)

    # ---------- Dashboard ----------
    def dashboard_stats(self):
        today = date.today()

        books = self.books.get_all()
        members = self.members.get_all()
        all_loans = self.loans.get_all()

        active_loans = [
            loan for loan in all_loans
            if not loan.is_returned
        ]

        overdue_loans = [
            loan for loan in active_loans
            if loan.due_date < today
        ]

        # Low stock means 1 to 5 available copies.
        # Display ALL books that meet this condition.
        low_stock_books = [
            book for book in books
            if 1 <= book.available_copies <= 5
        ]

        # Out of stock means no available copies.
        out_of_stock_books = [
            book for book in books
            if book.available_copies == 0
        ]

        recent_books = sorted(
            books,
            key=lambda book: str(book.created_at or ""),
            reverse=True
        )[:5]

        # Count how many times each book has been borrowed.
        borrow_counts = Counter(
            loan.book_id for loan in all_loans
        )

        book_titles = {
            book.id: book.title for book in books
        }

        most_borrowed = [
            {
                "book_title": book_titles[book_id],
                "borrow_count": count
            }
            for book_id, count in borrow_counts.most_common(5)
            if book_id in book_titles
        ]

        # Count total borrowing transactions for each member.
        member_borrow_counts = Counter(
            loan.member_id for loan in all_loans
        )

        member_names = {
            member.id: member.full_name for member in members
        }

        most_active_members = [
            {
                "member_id": member_id,
                "member_name": member_names[member_id],
                "borrow_count": count
            }
            for member_id, count in member_borrow_counts.most_common(5)
            if member_id in member_names
        ]

        recent_transactions = sorted(
            all_loans,
            key=lambda loan: loan.return_date or loan.borrow_date,
            reverse=True
        )[:8]

        return {
            "total_books": len(books),
            "total_members": len(members),
            "active_loans": len(active_loans),
            "overdue_loans": len(overdue_loans),
            "recent_books": recent_books,
            "low_stock_books": sorted(
                low_stock_books,
                key=lambda book: book.available_copies
            ),
            "out_of_stock_books": sorted(
                out_of_stock_books,
                key=lambda book: book.title.lower()
            ),
            "most_borrowed": most_borrowed,
            "most_active_members": most_active_members,
            "recent_transactions": recent_transactions,
        }
