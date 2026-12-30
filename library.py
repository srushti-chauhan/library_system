from abc import ABC, abstractmethod

class Item(ABC):
    def __init__(self, item_id, title, category):
        self.item_id = item_id
        self.title = title
        self.category = category
        self.available = True

    @abstractmethod
    def days_allowed(self):
        pass

    @abstractmethod
    def fine_per_day(self):
        pass

    def fine(self, days):
        late_days = max(0, days - self.days_allowed())
        return late_days * self.fine_per_day()


class Book(Item):
    def days_allowed(self):
        return 14

    def fine_per_day(self):
        return 2


class DVD(Item):
    def days_allowed(self):
        return 3

    def fine_per_day(self):
        return 5


class Member:
    limit = 2

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.__borrowed = set()

    def add(self, item_id):
        self.__borrowed.add(item_id)

    def remove(self, item_id):
        self.__borrowed.discard(item_id)

    def has(self, item_id):
        return item_id in self.__borrowed

    def count(self):
        return len(self.__borrowed)


class Teacher(Member):
    limit = 4


class Library:
    def __init__(self):
        self.items = {}       # Dictionary of items
        self.members = {}     # Dictionary of members
        self.history = []     # List of actions
        self.categories = set()

    def add_item(self, item):
        self.items[item.item_id] = item
        self.categories.add(item.category)

    def add_member(self, member):
        self.members[member.member_id] = member

    def borrow(self, member_id, item_id):
        if member_id not in self.members:
            print("Member not found.")
            return

        if item_id not in self.items:
            print("Item not found.")
            return

        member = self.members[member_id]
        item = self.items[item_id]

        if not item.available:
            print("Not available")
        elif member.count() >= member.limit:
            print("Limit reached")
        else:
            item.available = False
            member.add(item_id)
            self.history.append((member_id, item_id, "Borrow"))
            print("Borrowed:", item.title)

    def give_back(self, member_id, item_id, days):
        if member_id not in self.members:
            print("Member not found.")
            return

        if item_id not in self.items:
            print("Item not found.")
            return

        member = self.members[member_id]
        item = self.items[item_id]

        if not member.has(item_id):
            print("Not borrowed")
        else:
            member.remove(item_id)
            item.available = True
            self.history.append((member_id, item_id, "Return"))
            print("Fine: Rs.", item.fine(days))

    def show_items(self):
        print("\n--- Library Items ---")
        for item in self.items.values():
            status = "Available" if item.available else "Borrowed"
            print(item.item_id, "-", item.title, "-", status)

    def report(self):
        available_titles = [
            item.title for item in self.items.values() if item.available
        ]
        print("Available:", available_titles)
        print("Actions:", len(self.history))


def get_number(prompt):
    while True:
        try:
            number = int(input(prompt))
            return number
        except ValueError:
            print("Please enter a whole number.")


def show_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Show items")
    print("2. Borrow item")
    print("3. Return item")
    print("4. Show report")
    print("0. Exit")


def load_data(library):
    # Sample books and DVDs
    library.add_item(Book("B1", "Python Basics", "Coding"))
    library.add_item(Book("B2", "Learn SQL", "Coding"))
    library.add_item(DVD("D1", "Space Facts", "Science"))
    library.add_item(DVD("D2", "Ocean World", "Science"))

    # Sample members
    library.add_member(Member("M1", "Asha"))
    library.add_member(Member("M2", "Rahul"))
    library.add_member(Teacher("T1", "Mr. Rao"))


def main():
    library = Library()
    load_data(library)

    while True:
        show_menu()
        choice = get_number("Enter your choice: ")

        if choice == 1:
            library.show_items()

        elif choice == 2:
            member_id = input("Enter member ID: ").strip().upper()
            item_id = input("Enter item ID: ").strip().upper()
            library.borrow(member_id, item_id)

        elif choice == 3:
            member_id = input("Enter member ID: ").strip().upper()
            item_id = input("Enter item ID: ").strip().upper()
            days = get_number("How many days was the item kept? ")
            library.give_back(member_id, item_id, days)

        elif choice == 4:
            library.report()

        elif choice == 0:
            print("Thank you for using the Library Management System!")
            break

        else:
            print("Invalid choice. Please select 0 to 4.")


if __name__ == "__main__":
    main()
