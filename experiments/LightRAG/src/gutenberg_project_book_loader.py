import pandas as pd
import requests


class GutenbergProjectBookLoader:
    """
    A class to load books from Project Gutenberg.
    To work, it requires a CSV file with two columns: 'title' and 'url'.

    Usage:
        book_loader = GutenbergProjectBookLoader(csv_file_path='path/to/books.csv')
    """

    def __init__(
            self, csv_file_path:str,
            title_column:str='title',
            url_column:str='url'
    ):
        """
        Initializes the BookLoader with the path to the CSV file.

        Args:
            csv_file_path (str): The path to the CSV file containing book titles and URLs.
        """
        self.csv_file = csv_file_path
        self.book_data = pd.read_csv(csv_file_path)
        self.title_column = title_column
        self.url_column = url_column


    def get_all_titles(self) -> list:
        """
        Retrieves all book titles from the CSV file.

        Returns:
            list: A list of all book titles.
        """
        return self.book_data[self.title_column].tolist()
    

    def load_url(self, book_title:str) -> str:
        """
        Finds the URL of a book given its title.

        It preprocesses both the input and the book title to ensure
        case-insensitive matching.

        Args:
            book_title (str): The title of the book to search for.

        Returns:
            str: The URL of the book if found, otherwise None.
        """
        matched_books = self.book_data[self.book_data[self.title_column].str.lower() == book_title.lower()]

        if not matched_books.empty:
            return matched_books.iloc[0][self.url_column]
        else:
            return None
    
    def load_book(self, book_title:str) -> str:
        """
        Returns the book content given its title.
        """

        url = self.load_url(book_title)

        response = requests.get(url)
        response.raise_for_status()

        return response.text

if __name__ == "__main__":
    
    # Example usage
    csv_file_path = '../data/txt_books_urls.csv'
    title = "Alice's Adventures in Wonderland"

    book_url_finder = GutenbergProjectBookLoader(csv_file_path=csv_file_path)

    url = book_url_finder.load_url(title)
    content = book_url_finder.load_book(title)

    if url:
        print(f"URL for '{title}': {url}")
        print(f"Content for '{title}':\n{content[:100]}...")  # Print first 100 characters
        exit(0)
    else:
        print(f"Book '{title}' not found.")
        exit(1)