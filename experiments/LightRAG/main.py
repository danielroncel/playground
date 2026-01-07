import asyncio
from dotenv import load_dotenv

from lightrag import LightRAG, QueryParam
from lightrag.llm.openai import gpt_4o_mini_complete, openai_embed

from src.gutenberg_project_book_loader import GutenbergProjectBookLoader
from src.config_loader import ConfigLoader

CONFIG_FILE_PATH = "configs.json"
BOOK_CONFIG = "alice_adventures_in_wonderland"

# Load environment variables from .env file
load_dotenv()

async def main():
    # Load current config
    config_loader = ConfigLoader(
        config_file_path=CONFIG_FILE_PATH,
        book_config_name=BOOK_CONFIG
    )

    # Load book content
    book_loader = GutenbergProjectBookLoader(
        csv_file_path=config_loader.load_csv_file_path()
    )
    book_content = book_loader.load_book(
        book_title=config_loader.load_book_title()
    )

    # Initialize LightRAG
    rag = LightRAG(
        working_dir=config_loader.load_working_directory(),
        embedding_func=openai_embed,
        llm_model_func=gpt_4o_mini_complete,
    )
    await rag.initialize_storages()

    # Insert book content into RAG
    await rag.ainsert(book_content)

    queries = config_loader.load_queries()
    compare_with_naive = config_loader.load_compare_with_naive()

    # Run queries
    for idx, query in enumerate(queries):
        print(f"Running query {idx + 1}/{len(queries)}: {query}")

        result = await rag.aquery(
            query,
            param=QueryParam(mode='hybrid')
        )
        print(f"Hybrid mode:\n{result}")

        if compare_with_naive:
            naive_result = await rag.aquery(
                query,
                param=QueryParam(mode='default')
            )
            print(f"Default mode:\n{naive_result}")

        print('-'*50)

if __name__ == "__main__":
    asyncio.run(main())