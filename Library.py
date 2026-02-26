# Author: Sam Baird
# GitHub username: OSU-S13BAIRD
# Date: 02/26/2026
# Class: INTRO TO COMPUTER SCIENCE II (CS_162_400_W2026)
# Description: Contains LibraryItem, Book, Album, Movie, Patron, and Library classes
#              for simulating a library system with checkout, return, request, and fine
#              management functionality.


class LibraryItem:
    """Represents a library item that can be checked out by a patron."""

    def __init__(self, library_item_id, title):
        self._library_item_id = library_item_id
        self._title = title
        self._location = "ON_SHELF"
        self._checked_out_by = None
        self._requested_by = None
        self._date_checked_out = None

    def get_library_item_id(self):
        """Returns the unique identifier for this library item."""
        return self._library_item_id

    def get_title(self):
        """Returns the title of this library item."""
        return self._title

    def get_location(self):
        """Returns the current location of this library item."""
        return self._location

    def set_location(self, location):
        """Sets the location of this library item."""
        self._location = location

    def get_checked_out_by(self):
        """Returns the Patron who currently has this item checked out, or None."""
        return self._checked_out_by

    def set_checked_out_by(self, patron):
        """Sets the Patron who has this item checked out."""
        self._checked_out_by = patron

    def get_requested_by(self):
        """Returns the Patron who has placed a hold on this item, or None."""
        return self._requested_by

    def set_requested_by(self, patron):
        """Sets the Patron who has requested this item."""
        self._requested_by = patron

    def get_date_checked_out(self):
        """Returns the date this item was checked out."""
        return self._date_checked_out

    def set_date_checked_out(self, date):
        """Sets the date this item was checked out."""
        self._date_checked_out = date


class Book(LibraryItem):
    """Represents a book that can be checked out for 21 days."""

    def __init__(self, library_item_id, title, author):
        super().__init__(library_item_id, title)
        self._author = author

    def get_author(self):
        """Returns the author of this book."""
        return self._author

    def get_check_out_length(self):
        """Returns the number of days a book may be checked out (21)."""
        return 21


class Album(LibraryItem):
    """Represents an album that can be checked out for 14 days."""

    def __init__(self, library_item_id, title, artist):
        super().__init__(library_item_id, title)
        self._artist = artist

    def get_artist(self):
        """Returns the artist of this album."""
        return self._artist

    def get_check_out_length(self):
        """Returns the number of days an album may be checked out (14)."""
        return 14


class Movie(LibraryItem):
    """Represents a movie that can be checked out for 7 days."""

    def __init__(self, library_item_id, title, director):
        super().__init__(library_item_id, title)
        self._director = director

    def get_director(self):
        """Returns the director of this movie."""
        return self._director

    def get_check_out_length(self):
        """Returns the number of days a movie may be checked out (7)."""
        return 7


class Patron:
    """Represents a library patron who can check out and request items."""

    def __init__(self, patron_id, name):
        self._patron_id = patron_id
        self._name = name
        self._checked_out_items = {}
        self._fine_amount = 0.0

    def get_patron_id(self):
        """Returns the unique identifier for this patron."""
        return self._patron_id

    def get_name(self):
        """Returns the name of this patron."""
        return self._name

    def get_checked_out_items(self):
        """Returns the dictionary of items currently checked out by this patron."""
        return self._checked_out_items

    def get_fine_amount(self):
        """Returns the current fine amount owed by this patron."""
        return self._fine_amount

    def add_library_item(self, library_item):
        """Adds a LibraryItem to this patron's checked out items."""
        self._checked_out_items[library_item.get_library_item_id()] = library_item

    def remove_library_item(self, library_item):
        """Removes a LibraryItem from this patron's checked out items."""
        del self._checked_out_items[library_item.get_library_item_id()]

    def amend_fine(self, amount):
        """Adjusts the patron's fine by the given amount (positive or negative)."""
        self._fine_amount += amount


class Library:
    """Represents a library with a collection of items and registered patrons."""

    def __init__(self):
        self._holdings = {}
        self._members = {}
        self._current_date = 0

    def get_current_date(self):
        """Returns the current date of the library."""
        return self._current_date

    def add_library_item(self, library_item):
        """Adds a LibraryItem object to the library's holdings."""
        self._holdings[library_item.get_library_item_id()] = library_item

    def add_patron(self, patron):
        """Adds a Patron object to the library's membership."""
        self._members[patron.get_patron_id()] = patron

    def lookup_library_item_from_id(self, library_item_id):
        """Returns the LibraryItem with the given ID, or None if not found."""
        return self._holdings.get(library_item_id)

    def lookup_patron_from_id(self, patron_id):
        """Returns the Patron with the given ID, or None if not found."""
        return self._members.get(patron_id)

    def check_out_library_item(self, patron_id, library_item_id):
        """
        Checks out a library item to a patron.
        Returns a status string indicating the result.
        """
        patron = self.lookup_patron_from_id(patron_id)
        if patron is None:
            return "patron not found"

        item = self.lookup_library_item_from_id(library_item_id)
        if item is None:
            return "item not found"

        if item.get_location() == "CHECKED_OUT":
            return "item already checked out"

        requesting_patron = item.get_requested_by()
        if requesting_patron is not None and requesting_patron is not patron:
            return "item on hold by other patron"

        item.set_checked_out_by(patron)
        item.set_date_checked_out(self._current_date)
        item.set_location("CHECKED_OUT")

        if requesting_patron is patron:
            item.set_requested_by(None)

        patron.add_library_item(item)
        return "check out successful"

    def return_library_item(self, library_item_id):
        """
        Returns a library item to the library.
        Returns a status string indicating the result.
        """
        item = self.lookup_library_item_from_id(library_item_id)
        if item is None:
            return "item not found"

        if item.get_location() != "CHECKED_OUT":
            return "item already in library"

        borrower = item.get_checked_out_by()
        borrower.remove_library_item(item)
        item.set_checked_out_by(None)

        new_location = "ON_HOLD_SHELF" if item.get_requested_by() is not None else "ON_SHELF"
        item.set_location(new_location)

        return "return successful"

    def request_library_item(self, patron_id, library_item_id):
        """
        Places a hold request on a library item for a patron.
        Returns a status string indicating the result.
        """
        patron = self.lookup_patron_from_id(patron_id)
        if patron is None:
            return "patron not found"

        item = self.lookup_library_item_from_id(library_item_id)
        if item is None:
            return "item not found"

        if item.get_requested_by() is not None:
            return "item already on hold"

        item.set_requested_by(patron)

        if item.get_location() == "ON_SHELF":
            item.set_location("ON_HOLD_SHELF")

        return "request successful"

    def pay_fine(self, patron_id, amount):
        """
        Applies a fine payment for a patron.
        Returns a status string indicating the result.
        """
        patron = self.lookup_patron_from_id(patron_id)
        if patron is None:
            return "patron not found"

        patron.amend_fine(-amount)
        return "payment successful"

    def increment_current_date(self):
        """
        Advances the library date by one day and charges overdue fines
        of $0.10 per overdue item to each patron.
        """
        self._current_date += 1

        for patron in self._members.values():
            for item in patron.get_checked_out_items().values():
                days_held = self._current_date - item.get_date_checked_out()
                if days_held > item.get_check_out_length():
                    patron.amend_fine(0.10)
