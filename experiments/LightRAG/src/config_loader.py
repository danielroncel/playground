import json

class ConfigLoader:
    def __init__(self, config_file_path:str, book_config_name:str):
        self.config_file_path = config_file_path
        self.book_config_name = book_config_name
        self.config = self._load_config()
        self.book_config = self._load_book_config()

    def _load_config(self):
        with open(self.config_file_path, "r") as f:
            return json.load(f)

    def _load_book_config(self):
        return self.config.get(self.book_config_name, None)

    def load_csv_file_path(self,):
        return self.config.get('csv_file_path', None)
    
    def load_book_title(self):
        return self.book_config.get('book_title', None)

    def load_working_directory(self):
        return self.book_config.get('working_directory', None)
    
    def load_queries(self):
        return self.book_config.get('queries', None)
    
    def load_compare_with_naive(self):
        return self.book_config.get('compare_with_naive', None)