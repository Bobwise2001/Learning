public class Library {
    // Add the missing implementation to this class
    String address;
    Book[] collection = {};
    static String openinghours = "9AM to 5PM daily";

    public Library(String Libraryaddress) {
        address = Libraryaddress;
    }

    public void addBook(Book newbook) {
        Book[] updatedcollection = new Book[collection.length + 1];
        for (int i =0; i < collection.length; i++) {
            updatedcollection[i] = collection[i];
        }
        updatedcollection[updatedcollection.length-1] = newbook;
        collection = updatedcollection;
    }

    public static void printOpeningHours() {
        System.out.println(openinghours);
    }

    public void printAddress() {
        System.out.println(address);
    }

    public void borrowBook(String book) {
        Boolean exist = false;
        for (int i=0; i < collection.length; i++) {
            if (collection[i].title.equals(book)) {
                exist = true;
                if(!collection[i].borrowed) {
                    collection[i].borrowed();
                    System.out.println("You successfully borrowed The Lord of the Rings");
                } else {
                    System.out.println("Sorry, this book is already borrowed.");
                }
                break;
            }
        }
        if (!exist)
            System.out.println("Sorry, this book is not in our catalog.");
    }

    public void printAvailableBooks() {
        if (collection.length != 0) {
            for (int i=0; i<collection.length; i++) {
                if (!collection[i].isBorrowed())
                    System.out.println(collection[i].title);
            }
        } else {
            System.out.println("No book in catalog");
        }
        
    }

    public void returnBook(String book) {
        Boolean exist = false;
        for (int i=0; i<collection.length; i++) {
            if (collection[i].title.equals(book)){
                exist = true;
                if (collection[i].isBorrowed()) {
                    collection[i].returned();
                    break;
                } else {
                    System.out.println("Sorry, this is not our library's rented book.");
                }
            }
        }
        if (!exist)
            System.out.println("Sorry, this book doen't belong to our library.");
    }

    public static void main(String[] args) {
        // Create two libraries
        Library firstLibrary = new Library("10 Main St.");
        Library secondLibrary = new Library("228 Liberty St.");

        // Add four books to the first library
        firstLibrary.addBook(new Book("The Da Vinci Code"));
        firstLibrary.addBook(new Book("Le Petit Prince"));
        firstLibrary.addBook(new Book("A Tale of Two Cities"));
        firstLibrary.addBook(new Book("The Lord of the Rings"));

        // Print opening hours and the addresses
        System.out.println("Library hours:");
        printOpeningHours();
        System.out.println();

        System.out.println("Library addresses:");
        firstLibrary.printAddress();
        secondLibrary.printAddress();
        System.out.println();

        // Try to borrow The Lords of the Rings from both libraries
        System.out.println("Borrowing The Lord of the Rings:");
        firstLibrary.borrowBook("The Lord of the Rings");
        firstLibrary.borrowBook("The Lord of the Rings");
        secondLibrary.borrowBook("The Lord of the Rings");
        System.out.println();

        // Print the titles of all available books from both libraries
        System.out.println("Books available in the first library:");
        firstLibrary.printAvailableBooks();
        System.out.println();
        System.out.println("Books available in the second library:");
        secondLibrary.printAvailableBooks();
        System.out.println();

        // Return The Lords of the Rings to the first library
        System.out.println("Returning The Lord of the Rings:");
        firstLibrary.returnBook("The Lord of the Rings");
        System.out.println();

        // Print the titles of available from the first library
        System.out.println("Books available in the first library:");
        firstLibrary.printAvailableBooks();
    }
} 